"""Analytics and exporter tests for Damage Claims."""
from __future__ import annotations

from app.analytics.metrics.claims import DamageClaimAnalytics
from app.domain.models.claims import DamageClaim
from app.infrastructure.exporters.claims import export_csv, export_json, export_markdown


def test_claims_analytics_summary_and_buckets() -> None:
    items = [
        DamageClaim(id=1, **{'name': 'Damage Claims Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 73, 'secondary_value': 4, 'target_value': 78, 'priority': 5, 'notes': 'Primary operational entry for Damage Claims.'}),
        DamageClaim(id=2, **{'name': 'Damage Claims Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 34, 'secondary_value': 2, 'target_value': 44, 'priority': 2, 'notes': 'Secondary baseline record for Damage Claims.'}),
    ]
    summary = DamageClaimAnalytics.summarize(items)
    assert summary["module"] == "claims"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 107
    assert isinstance(summary["status_breakdown"], dict)
    top = DamageClaimAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = DamageClaimAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = DamageClaimAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_claims_exporters() -> None:
    items = [DamageClaim(id=1, **{'name': 'Damage Claims Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 73, 'secondary_value': 4, 'target_value': 78, 'priority': 5, 'notes': 'Primary operational entry for Damage Claims.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Damage Claims Record Alpha' in json_text
    assert "# Damage Claims Export" in md_text
