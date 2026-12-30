"""Analytics and exporter tests for Fraud Flags."""
from __future__ import annotations

from app.analytics.metrics.fraud_flags import FraudReviewAnalytics
from app.domain.models.fraud_flags import FraudReview
from app.infrastructure.exporters.fraud_flags import export_csv, export_json, export_markdown


def test_fraud_flags_analytics_summary_and_buckets() -> None:
    items = [
        FraudReview(id=1, **{'name': 'Fraud Flags Record Alpha', 'category': 'risk', 'status': 'active', 'metric_value': 85, 'secondary_value': 3, 'target_value': 90, 'priority': 1, 'notes': 'Primary operational entry for Fraud Flags.'}),
        FraudReview(id=2, **{'name': 'Fraud Flags Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 40, 'secondary_value': 4, 'target_value': 50, 'priority': 3, 'notes': 'Secondary baseline record for Fraud Flags.'}),
    ]
    summary = FraudReviewAnalytics.summarize(items)
    assert summary["module"] == "fraud_flags"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 125
    assert isinstance(summary["status_breakdown"], dict)
    top = FraudReviewAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = FraudReviewAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = FraudReviewAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_fraud_flags_exporters() -> None:
    items = [FraudReview(id=1, **{'name': 'Fraud Flags Record Alpha', 'category': 'risk', 'status': 'active', 'metric_value': 85, 'secondary_value': 3, 'target_value': 90, 'priority': 1, 'notes': 'Primary operational entry for Fraud Flags.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Fraud Flags Record Alpha' in json_text
    assert "# Fraud Flags Export" in md_text
