"""Analytics and exporter tests for Insurance Claims."""
from __future__ import annotations

from app.analytics.metrics.insurance import InsuranceClaimAnalytics
from app.domain.models.insurance import InsuranceClaim
from app.infrastructure.exporters.insurance import export_csv, export_json, export_markdown


def test_insurance_analytics_summary_and_buckets() -> None:
    items = [
        InsuranceClaim(id=1, **{'name': 'Insurance Claims Record Alpha', 'category': 'billing', 'status': 'active', 'metric_value': 61, 'secondary_value': 5, 'target_value': 66, 'priority': 4, 'notes': 'Primary operational entry for Insurance Claims.'}),
        InsuranceClaim(id=2, **{'name': 'Insurance Claims Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 28, 'secondary_value': 4, 'target_value': 38, 'priority': 1, 'notes': 'Secondary baseline record for Insurance Claims.'}),
    ]
    summary = InsuranceClaimAnalytics.summarize(items)
    assert summary["module"] == "insurance"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 89
    assert isinstance(summary["status_breakdown"], dict)
    top = InsuranceClaimAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = InsuranceClaimAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = InsuranceClaimAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_insurance_exporters() -> None:
    items = [InsuranceClaim(id=1, **{'name': 'Insurance Claims Record Alpha', 'category': 'billing', 'status': 'active', 'metric_value': 61, 'secondary_value': 5, 'target_value': 66, 'priority': 4, 'notes': 'Primary operational entry for Insurance Claims.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Insurance Claims Record Alpha' in json_text
    assert "# Insurance Claims Export" in md_text
