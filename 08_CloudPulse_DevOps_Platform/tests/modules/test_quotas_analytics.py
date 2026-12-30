"""Analytics and exporter tests for Quotas."""
from __future__ import annotations

from app.analytics.metrics.quotas import ResourceQuotaAnalytics
from app.domain.models.quotas import ResourceQuota
from app.infrastructure.exporters.quotas import export_csv, export_json, export_markdown


def test_quotas_analytics_summary_and_buckets() -> None:
    items = [
        ResourceQuota(id=1, **{'name': 'Quotas Record Alpha', 'category': 'infra', 'status': 'active', 'metric_value': 75, 'secondary_value': 5, 'target_value': 80, 'priority': 1, 'notes': 'Primary operational entry for Quotas.'}),
        ResourceQuota(id=2, **{'name': 'Quotas Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 35, 'secondary_value': 3, 'target_value': 45, 'priority': 3, 'notes': 'Secondary baseline record for Quotas.'}),
    ]
    summary = ResourceQuotaAnalytics.summarize(items)
    assert summary["module"] == "quotas"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 110
    assert isinstance(summary["status_breakdown"], dict)
    top = ResourceQuotaAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = ResourceQuotaAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = ResourceQuotaAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_quotas_exporters() -> None:
    items = [ResourceQuota(id=1, **{'name': 'Quotas Record Alpha', 'category': 'infra', 'status': 'active', 'metric_value': 75, 'secondary_value': 5, 'target_value': 80, 'priority': 1, 'notes': 'Primary operational entry for Quotas.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Quotas Record Alpha' in json_text
    assert "# Quotas Export" in md_text
