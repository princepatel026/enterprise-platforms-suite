"""Analytics and exporter tests for Referrals."""
from __future__ import annotations

from app.analytics.metrics.referrals import ReferralCaseAnalytics
from app.domain.models.referrals import ReferralCase
from app.infrastructure.exporters.referrals import export_csv, export_json, export_markdown


def test_referrals_analytics_summary_and_buckets() -> None:
    items = [
        ReferralCase(id=1, **{'name': 'Referrals Record Alpha', 'category': 'clinical', 'status': 'active', 'metric_value': 59, 'secondary_value': 4, 'target_value': 64, 'priority': 3, 'notes': 'Primary operational entry for Referrals.'}),
        ReferralCase(id=2, **{'name': 'Referrals Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 27, 'secondary_value': 3, 'target_value': 37, 'priority': 5, 'notes': 'Secondary baseline record for Referrals.'}),
    ]
    summary = ReferralCaseAnalytics.summarize(items)
    assert summary["module"] == "referrals"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 86
    assert isinstance(summary["status_breakdown"], dict)
    top = ReferralCaseAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = ReferralCaseAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = ReferralCaseAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_referrals_exporters() -> None:
    items = [ReferralCase(id=1, **{'name': 'Referrals Record Alpha', 'category': 'clinical', 'status': 'active', 'metric_value': 59, 'secondary_value': 4, 'target_value': 64, 'priority': 3, 'notes': 'Primary operational entry for Referrals.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Referrals Record Alpha' in json_text
    assert "# Referrals Export" in md_text
