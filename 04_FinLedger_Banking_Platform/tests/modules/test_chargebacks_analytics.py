"""Analytics and exporter tests for Chargebacks."""
from __future__ import annotations

from app.analytics.metrics.chargebacks import ChargebackCaseAnalytics
from app.domain.models.chargebacks import ChargebackCase
from app.infrastructure.exporters.chargebacks import export_csv, export_json, export_markdown


def test_chargebacks_analytics_summary_and_buckets() -> None:
    items = [
        ChargebackCase(id=1, **{'name': 'Chargebacks Record Alpha', 'category': 'risk', 'status': 'active', 'metric_value': 67, 'secondary_value': 8, 'target_value': 72, 'priority': 2, 'notes': 'Primary operational entry for Chargebacks.'}),
        ChargebackCase(id=2, **{'name': 'Chargebacks Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 31, 'secondary_value': 3, 'target_value': 41, 'priority': 4, 'notes': 'Secondary baseline record for Chargebacks.'}),
    ]
    summary = ChargebackCaseAnalytics.summarize(items)
    assert summary["module"] == "chargebacks"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 98
    assert isinstance(summary["status_breakdown"], dict)
    top = ChargebackCaseAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = ChargebackCaseAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = ChargebackCaseAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_chargebacks_exporters() -> None:
    items = [ChargebackCase(id=1, **{'name': 'Chargebacks Record Alpha', 'category': 'risk', 'status': 'active', 'metric_value': 67, 'secondary_value': 8, 'target_value': 72, 'priority': 2, 'notes': 'Primary operational entry for Chargebacks.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Chargebacks Record Alpha' in json_text
    assert "# Chargebacks Export" in md_text
