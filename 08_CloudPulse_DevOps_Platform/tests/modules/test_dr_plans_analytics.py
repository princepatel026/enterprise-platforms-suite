"""Analytics and exporter tests for DR Plans."""
from __future__ import annotations

from app.analytics.metrics.dr_plans import DrPlaybookAnalytics
from app.domain.models.dr_plans import DrPlaybook
from app.infrastructure.exporters.dr_plans import export_csv, export_json, export_markdown


def test_dr_plans_analytics_summary_and_buckets() -> None:
    items = [
        DrPlaybook(id=1, **{'name': 'DR Plans Record Alpha', 'category': 'resilience', 'status': 'active', 'metric_value': 71, 'secondary_value': 3, 'target_value': 76, 'priority': 4, 'notes': 'Primary operational entry for DR Plans.'}),
        DrPlaybook(id=2, **{'name': 'DR Plans Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 33, 'secondary_value': 1, 'target_value': 43, 'priority': 1, 'notes': 'Secondary baseline record for DR Plans.'}),
    ]
    summary = DrPlaybookAnalytics.summarize(items)
    assert summary["module"] == "dr_plans"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 104
    assert isinstance(summary["status_breakdown"], dict)
    top = DrPlaybookAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = DrPlaybookAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = DrPlaybookAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_dr_plans_exporters() -> None:
    items = [DrPlaybook(id=1, **{'name': 'DR Plans Record Alpha', 'category': 'resilience', 'status': 'active', 'metric_value': 71, 'secondary_value': 3, 'target_value': 76, 'priority': 4, 'notes': 'Primary operational entry for DR Plans.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'DR Plans Record Alpha' in json_text
    assert "# DR Plans Export" in md_text
