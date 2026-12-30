"""Analytics and exporter tests for Inspections."""
from __future__ import annotations

from app.analytics.metrics.inspections import SiteInspectionAnalytics
from app.domain.models.inspections import SiteInspection
from app.infrastructure.exporters.inspections import export_csv, export_json, export_markdown


def test_inspections_analytics_summary_and_buckets() -> None:
    items = [
        SiteInspection(id=1, **{'name': 'Inspections Record Alpha', 'category': 'services', 'status': 'active', 'metric_value': 73, 'secondary_value': 4, 'target_value': 78, 'priority': 5, 'notes': 'Primary operational entry for Inspections.'}),
        SiteInspection(id=2, **{'name': 'Inspections Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 34, 'secondary_value': 2, 'target_value': 44, 'priority': 2, 'notes': 'Secondary baseline record for Inspections.'}),
    ]
    summary = SiteInspectionAnalytics.summarize(items)
    assert summary["module"] == "inspections"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 107
    assert isinstance(summary["status_breakdown"], dict)
    top = SiteInspectionAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = SiteInspectionAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = SiteInspectionAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_inspections_exporters() -> None:
    items = [SiteInspection(id=1, **{'name': 'Inspections Record Alpha', 'category': 'services', 'status': 'active', 'metric_value': 73, 'secondary_value': 4, 'target_value': 78, 'priority': 5, 'notes': 'Primary operational entry for Inspections.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Inspections Record Alpha' in json_text
    assert "# Inspections Export" in md_text
