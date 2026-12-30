"""Analytics and exporter tests for HR Cases."""
from __future__ import annotations

from app.analytics.metrics.grievances import HrCaseAnalytics
from app.domain.models.grievances import HrCase
from app.infrastructure.exporters.grievances import export_csv, export_json, export_markdown


def test_grievances_analytics_summary_and_buckets() -> None:
    items = [
        HrCase(id=1, **{'name': 'HR Cases Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 85, 'secondary_value': 3, 'target_value': 90, 'priority': 1, 'notes': 'Primary operational entry for HR Cases.'}),
        HrCase(id=2, **{'name': 'HR Cases Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 40, 'secondary_value': 4, 'target_value': 50, 'priority': 3, 'notes': 'Secondary baseline record for HR Cases.'}),
    ]
    summary = HrCaseAnalytics.summarize(items)
    assert summary["module"] == "grievances"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 125
    assert isinstance(summary["status_breakdown"], dict)
    top = HrCaseAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = HrCaseAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = HrCaseAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_grievances_exporters() -> None:
    items = [HrCase(id=1, **{'name': 'HR Cases Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 85, 'secondary_value': 3, 'target_value': 90, 'priority': 1, 'notes': 'Primary operational entry for HR Cases.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'HR Cases Record Alpha' in json_text
    assert "# HR Cases Export" in md_text
