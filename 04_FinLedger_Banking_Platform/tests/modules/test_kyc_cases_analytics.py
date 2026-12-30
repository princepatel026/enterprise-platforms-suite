"""Analytics and exporter tests for KYC Verification."""
from __future__ import annotations

from app.analytics.metrics.kyc_cases import KycCaseAnalytics
from app.domain.models.kyc_cases import KycCase
from app.infrastructure.exporters.kyc_cases import export_csv, export_json, export_markdown


def test_kyc_cases_analytics_summary_and_buckets() -> None:
    items = [
        KycCase(id=1, **{'name': 'KYC Verification Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 41, 'secondary_value': 9, 'target_value': 46, 'priority': 4, 'notes': 'Primary operational entry for KYC Verification.'}),
        KycCase(id=2, **{'name': 'KYC Verification Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 18, 'secondary_value': 2, 'target_value': 28, 'priority': 1, 'notes': 'Secondary baseline record for KYC Verification.'}),
    ]
    summary = KycCaseAnalytics.summarize(items)
    assert summary["module"] == "kyc_cases"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 59
    assert isinstance(summary["status_breakdown"], dict)
    top = KycCaseAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = KycCaseAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = KycCaseAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_kyc_cases_exporters() -> None:
    items = [KycCase(id=1, **{'name': 'KYC Verification Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 41, 'secondary_value': 9, 'target_value': 46, 'priority': 4, 'notes': 'Primary operational entry for KYC Verification.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'KYC Verification Record Alpha' in json_text
    assert "# KYC Verification Export" in md_text
