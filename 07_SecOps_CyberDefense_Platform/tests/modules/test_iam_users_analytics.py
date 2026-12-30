"""Analytics and exporter tests for IAM Identities."""
from __future__ import annotations

from app.analytics.metrics.iam_users import IdentityRecordAnalytics
from app.domain.models.iam_users import IdentityRecord
from app.infrastructure.exporters.iam_users import export_csv, export_json, export_markdown


def test_iam_users_analytics_summary_and_buckets() -> None:
    items = [
        IdentityRecord(id=1, **{'name': 'IAM Identities Record Alpha', 'category': 'iam', 'status': 'active', 'metric_value': 49, 'secondary_value': 6, 'target_value': 54, 'priority': 3, 'notes': 'Primary operational entry for IAM Identities.'}),
        IdentityRecord(id=2, **{'name': 'IAM Identities Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 22, 'secondary_value': 2, 'target_value': 32, 'priority': 5, 'notes': 'Secondary baseline record for IAM Identities.'}),
    ]
    summary = IdentityRecordAnalytics.summarize(items)
    assert summary["module"] == "iam_users"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 71
    assert isinstance(summary["status_breakdown"], dict)
    top = IdentityRecordAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = IdentityRecordAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = IdentityRecordAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_iam_users_exporters() -> None:
    items = [IdentityRecord(id=1, **{'name': 'IAM Identities Record Alpha', 'category': 'iam', 'status': 'active', 'metric_value': 49, 'secondary_value': 6, 'target_value': 54, 'priority': 3, 'notes': 'Primary operational entry for IAM Identities.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'IAM Identities Record Alpha' in json_text
    assert "# IAM Identities Export" in md_text
