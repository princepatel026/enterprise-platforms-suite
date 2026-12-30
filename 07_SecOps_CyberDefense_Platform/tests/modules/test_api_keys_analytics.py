"""Analytics and exporter tests for API Key Audits."""
from __future__ import annotations

from app.analytics.metrics.api_keys import ApiKeyAuditAnalytics
from app.domain.models.api_keys import ApiKeyAudit
from app.infrastructure.exporters.api_keys import export_csv, export_json, export_markdown


def test_api_keys_analytics_summary_and_buckets() -> None:
    items = [
        ApiKeyAudit(id=1, **{'name': 'API Key Audits Record Alpha', 'category': 'iam', 'status': 'active', 'metric_value': 79, 'secondary_value': 7, 'target_value': 84, 'priority': 3, 'notes': 'Primary operational entry for API Key Audits.'}),
        ApiKeyAudit(id=2, **{'name': 'API Key Audits Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 37, 'secondary_value': 1, 'target_value': 47, 'priority': 5, 'notes': 'Secondary baseline record for API Key Audits.'}),
    ]
    summary = ApiKeyAuditAnalytics.summarize(items)
    assert summary["module"] == "api_keys"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 116
    assert isinstance(summary["status_breakdown"], dict)
    top = ApiKeyAuditAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = ApiKeyAuditAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = ApiKeyAuditAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_api_keys_exporters() -> None:
    items = [ApiKeyAudit(id=1, **{'name': 'API Key Audits Record Alpha', 'category': 'iam', 'status': 'active', 'metric_value': 79, 'secondary_value': 7, 'target_value': 84, 'priority': 3, 'notes': 'Primary operational entry for API Key Audits.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'API Key Audits Record Alpha' in json_text
    assert "# API Key Audits Export" in md_text
