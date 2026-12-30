"""Analytics and exporter tests for Credit Checks."""
from __future__ import annotations

from app.analytics.metrics.credit_scores import CreditCheckAnalytics
from app.domain.models.credit_scores import CreditCheck
from app.infrastructure.exporters.credit_scores import export_csv, export_json, export_markdown


def test_credit_scores_analytics_summary_and_buckets() -> None:
    items = [
        CreditCheck(id=1, **{'name': 'Credit Checks Record Alpha', 'category': 'risk', 'status': 'active', 'metric_value': 39, 'secondary_value': 8, 'target_value': 44, 'priority': 3, 'notes': 'Primary operational entry for Credit Checks.'}),
        CreditCheck(id=2, **{'name': 'Credit Checks Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 17, 'secondary_value': 1, 'target_value': 27, 'priority': 5, 'notes': 'Secondary baseline record for Credit Checks.'}),
    ]
    summary = CreditCheckAnalytics.summarize(items)
    assert summary["module"] == "credit_scores"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 56
    assert isinstance(summary["status_breakdown"], dict)
    top = CreditCheckAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = CreditCheckAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = CreditCheckAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_credit_scores_exporters() -> None:
    items = [CreditCheck(id=1, **{'name': 'Credit Checks Record Alpha', 'category': 'risk', 'status': 'active', 'metric_value': 39, 'secondary_value': 8, 'target_value': 44, 'priority': 3, 'notes': 'Primary operational entry for Credit Checks.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Credit Checks Record Alpha' in json_text
    assert "# Credit Checks Export" in md_text
