"""Analytics and exporter tests for Archives."""
from __future__ import annotations

from app.analytics.metrics.archives import AcademicArchiveAnalytics
from app.domain.models.archives import AcademicArchive
from app.infrastructure.exporters.archives import export_csv, export_json, export_markdown


def test_archives_analytics_summary_and_buckets() -> None:
    items = [
        AcademicArchive(id=1, **{'name': 'Archives Record Alpha', 'category': 'admin', 'status': 'active', 'metric_value': 89, 'secondary_value': 5, 'target_value': 94, 'priority': 3, 'notes': 'Primary operational entry for Archives.'}),
        AcademicArchive(id=2, **{'name': 'Archives Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 42, 'secondary_value': 2, 'target_value': 52, 'priority': 5, 'notes': 'Secondary baseline record for Archives.'}),
    ]
    summary = AcademicArchiveAnalytics.summarize(items)
    assert summary["module"] == "archives"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 131
    assert isinstance(summary["status_breakdown"], dict)
    top = AcademicArchiveAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = AcademicArchiveAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = AcademicArchiveAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_archives_exporters() -> None:
    items = [AcademicArchive(id=1, **{'name': 'Archives Record Alpha', 'category': 'admin', 'status': 'active', 'metric_value': 89, 'secondary_value': 5, 'target_value': 94, 'priority': 3, 'notes': 'Primary operational entry for Archives.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Archives Record Alpha' in json_text
    assert "# Archives Export" in md_text
