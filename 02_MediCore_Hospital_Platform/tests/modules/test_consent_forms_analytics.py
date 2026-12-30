"""Analytics and exporter tests for Consent Forms."""
from __future__ import annotations

from app.analytics.metrics.consent_forms import ConsentFormAnalytics
from app.domain.models.consent_forms import ConsentForm
from app.infrastructure.exporters.consent_forms import export_csv, export_json, export_markdown


def test_consent_forms_analytics_summary_and_buckets() -> None:
    items = [
        ConsentForm(id=1, **{'name': 'Consent Forms Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 87, 'secondary_value': 4, 'target_value': 92, 'priority': 2, 'notes': 'Primary operational entry for Consent Forms.'}),
        ConsentForm(id=2, **{'name': 'Consent Forms Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 41, 'secondary_value': 1, 'target_value': 51, 'priority': 4, 'notes': 'Secondary baseline record for Consent Forms.'}),
    ]
    summary = ConsentFormAnalytics.summarize(items)
    assert summary["module"] == "consent_forms"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 128
    assert isinstance(summary["status_breakdown"], dict)
    top = ConsentFormAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = ConsentFormAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = ConsentFormAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_consent_forms_exporters() -> None:
    items = [ConsentForm(id=1, **{'name': 'Consent Forms Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 87, 'secondary_value': 4, 'target_value': 92, 'priority': 2, 'notes': 'Primary operational entry for Consent Forms.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Consent Forms Record Alpha' in json_text
    assert "# Consent Forms Export" in md_text
