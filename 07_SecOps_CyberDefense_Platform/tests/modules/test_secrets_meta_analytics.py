"""Analytics and exporter tests for Secrets Vault."""
from __future__ import annotations

from app.analytics.metrics.secrets_meta import SecretMetadataAnalytics
from app.domain.models.secrets_meta import SecretMetadata
from app.infrastructure.exporters.secrets_meta import export_csv, export_json, export_markdown


def test_secrets_meta_analytics_summary_and_buckets() -> None:
    items = [
        SecretMetadata(id=1, **{'name': 'Secrets Vault Record Alpha', 'category': 'iam', 'status': 'active', 'metric_value': 55, 'secondary_value': 9, 'target_value': 60, 'priority': 1, 'notes': 'Primary operational entry for Secrets Vault.'}),
        SecretMetadata(id=2, **{'name': 'Secrets Vault Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 25, 'secondary_value': 1, 'target_value': 35, 'priority': 3, 'notes': 'Secondary baseline record for Secrets Vault.'}),
    ]
    summary = SecretMetadataAnalytics.summarize(items)
    assert summary["module"] == "secrets_meta"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 80
    assert isinstance(summary["status_breakdown"], dict)
    top = SecretMetadataAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = SecretMetadataAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = SecretMetadataAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_secrets_meta_exporters() -> None:
    items = [SecretMetadata(id=1, **{'name': 'Secrets Vault Record Alpha', 'category': 'iam', 'status': 'active', 'metric_value': 55, 'secondary_value': 9, 'target_value': 60, 'priority': 1, 'notes': 'Primary operational entry for Secrets Vault.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Secrets Vault Record Alpha' in json_text
    assert "# Secrets Vault Export" in md_text
