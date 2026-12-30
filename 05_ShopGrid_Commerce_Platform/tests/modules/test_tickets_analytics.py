"""Analytics and exporter tests for Support Cases."""
from __future__ import annotations

from app.analytics.metrics.tickets import SupportCaseAnalytics
from app.domain.models.tickets import SupportCase
from app.infrastructure.exporters.tickets import export_csv, export_json, export_markdown


def test_tickets_analytics_summary_and_buckets() -> None:
    items = [
        SupportCase(id=1, **{'name': 'Support Cases Record Alpha', 'category': 'support', 'status': 'active', 'metric_value': 67, 'secondary_value': 8, 'target_value': 72, 'priority': 2, 'notes': 'Primary operational entry for Support Cases.'}),
        SupportCase(id=2, **{'name': 'Support Cases Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 31, 'secondary_value': 3, 'target_value': 41, 'priority': 4, 'notes': 'Secondary baseline record for Support Cases.'}),
    ]
    summary = SupportCaseAnalytics.summarize(items)
    assert summary["module"] == "tickets"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 98
    assert isinstance(summary["status_breakdown"], dict)
    top = SupportCaseAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = SupportCaseAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = SupportCaseAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_tickets_exporters() -> None:
    items = [SupportCase(id=1, **{'name': 'Support Cases Record Alpha', 'category': 'support', 'status': 'active', 'metric_value': 67, 'secondary_value': 8, 'target_value': 72, 'priority': 2, 'notes': 'Primary operational entry for Support Cases.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Support Cases Record Alpha' in json_text
    assert "# Support Cases Export" in md_text
