"""Analytics and exporter tests for Inspections."""
from __future__ import annotations

from app.analytics.metrics.inspections import SafetyCheckAnalytics
from app.domain.models.inspections import SafetyCheck
from app.infrastructure.exporters.inspections import export_csv, export_json, export_markdown


def test_inspections_analytics_summary_and_buckets() -> None:
    items = [
        SafetyCheck(id=1, **{'name': 'Inspections Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 63, 'secondary_value': 6, 'target_value': 68, 'priority': 5, 'notes': 'Primary operational entry for Inspections.'}),
        SafetyCheck(id=2, **{'name': 'Inspections Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 29, 'secondary_value': 1, 'target_value': 39, 'priority': 2, 'notes': 'Secondary baseline record for Inspections.'}),
    ]
    summary = SafetyCheckAnalytics.summarize(items)
    assert summary["module"] == "inspections"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 92
    assert isinstance(summary["status_breakdown"], dict)
    top = SafetyCheckAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = SafetyCheckAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = SafetyCheckAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_inspections_exporters() -> None:
    items = [SafetyCheck(id=1, **{'name': 'Inspections Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 63, 'secondary_value': 6, 'target_value': 68, 'priority': 5, 'notes': 'Primary operational entry for Inspections.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Inspections Record Alpha' in json_text
    assert "# Inspections Export" in md_text
