"""Analytics and exporter tests for Fraud Rules."""
from __future__ import annotations

from app.analytics.metrics.fraud_rules import FraudRuleAnalytics
from app.domain.models.fraud_rules import FraudRule
from app.infrastructure.exporters.fraud_rules import export_csv, export_json, export_markdown


def test_fraud_rules_analytics_summary_and_buckets() -> None:
    items = [
        FraudRule(id=1, **{'name': 'Fraud Rules Record Alpha', 'category': 'risk', 'status': 'active', 'metric_value': 45, 'secondary_value': 4, 'target_value': 50, 'priority': 1, 'notes': 'Primary operational entry for Fraud Rules.'}),
        FraudRule(id=2, **{'name': 'Fraud Rules Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 20, 'secondary_value': 4, 'target_value': 30, 'priority': 3, 'notes': 'Secondary baseline record for Fraud Rules.'}),
    ]
    summary = FraudRuleAnalytics.summarize(items)
    assert summary["module"] == "fraud_rules"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 65
    assert isinstance(summary["status_breakdown"], dict)
    top = FraudRuleAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = FraudRuleAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = FraudRuleAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_fraud_rules_exporters() -> None:
    items = [FraudRule(id=1, **{'name': 'Fraud Rules Record Alpha', 'category': 'risk', 'status': 'active', 'metric_value': 45, 'secondary_value': 4, 'target_value': 50, 'priority': 1, 'notes': 'Primary operational entry for Fraud Rules.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Fraud Rules Record Alpha' in json_text
    assert "# Fraud Rules Export" in md_text
