"""Analytics and exporter tests for Internships."""
from __future__ import annotations

from app.analytics.metrics.internships import InternshipLogAnalytics
from app.domain.models.internships import InternshipLog
from app.infrastructure.exporters.internships import export_csv, export_json, export_markdown


def test_internships_analytics_summary_and_buckets() -> None:
    items = [
        InternshipLog(id=1, **{'name': 'Internships Record Alpha', 'category': 'career', 'status': 'active', 'metric_value': 61, 'secondary_value': 5, 'target_value': 66, 'priority': 4, 'notes': 'Primary operational entry for Internships.'}),
        InternshipLog(id=2, **{'name': 'Internships Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 28, 'secondary_value': 4, 'target_value': 38, 'priority': 1, 'notes': 'Secondary baseline record for Internships.'}),
    ]
    summary = InternshipLogAnalytics.summarize(items)
    assert summary["module"] == "internships"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 89
    assert isinstance(summary["status_breakdown"], dict)
    top = InternshipLogAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = InternshipLogAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = InternshipLogAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_internships_exporters() -> None:
    items = [InternshipLog(id=1, **{'name': 'Internships Record Alpha', 'category': 'career', 'status': 'active', 'metric_value': 61, 'secondary_value': 5, 'target_value': 66, 'priority': 4, 'notes': 'Primary operational entry for Internships.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Internships Record Alpha' in json_text
    assert "# Internships Export" in md_text
