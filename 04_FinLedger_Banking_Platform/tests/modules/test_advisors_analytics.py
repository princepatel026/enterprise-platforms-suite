"""Analytics and exporter tests for Advisors."""
from __future__ import annotations

from app.analytics.metrics.advisors import AdvisorProfileAnalytics
from app.domain.models.advisors import AdvisorProfile
from app.infrastructure.exporters.advisors import export_csv, export_json, export_markdown


def test_advisors_analytics_summary_and_buckets() -> None:
    items = [
        AdvisorProfile(id=1, **{'name': 'Advisors Record Alpha', 'category': 'wealth', 'status': 'active', 'metric_value': 81, 'secondary_value': 8, 'target_value': 86, 'priority': 4, 'notes': 'Primary operational entry for Advisors.'}),
        AdvisorProfile(id=2, **{'name': 'Advisors Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 38, 'secondary_value': 2, 'target_value': 48, 'priority': 1, 'notes': 'Secondary baseline record for Advisors.'}),
    ]
    summary = AdvisorProfileAnalytics.summarize(items)
    assert summary["module"] == "advisors"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 119
    assert isinstance(summary["status_breakdown"], dict)
    top = AdvisorProfileAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = AdvisorProfileAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = AdvisorProfileAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_advisors_exporters() -> None:
    items = [AdvisorProfile(id=1, **{'name': 'Advisors Record Alpha', 'category': 'wealth', 'status': 'active', 'metric_value': 81, 'secondary_value': 8, 'target_value': 86, 'priority': 4, 'notes': 'Primary operational entry for Advisors.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Advisors Record Alpha' in json_text
    assert "# Advisors Export" in md_text
