"""Analytics and exporter tests for Rate Cards."""
from __future__ import annotations

from app.analytics.metrics.rate_cards import RateCardAnalytics
from app.domain.models.rate_cards import RateCard
from app.infrastructure.exporters.rate_cards import export_csv, export_json, export_markdown


def test_rate_cards_analytics_summary_and_buckets() -> None:
    items = [
        RateCard(id=1, **{'name': 'Rate Cards Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 77, 'secondary_value': 6, 'target_value': 82, 'priority': 2, 'notes': 'Primary operational entry for Rate Cards.'}),
        RateCard(id=2, **{'name': 'Rate Cards Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 36, 'secondary_value': 4, 'target_value': 46, 'priority': 4, 'notes': 'Secondary baseline record for Rate Cards.'}),
    ]
    summary = RateCardAnalytics.summarize(items)
    assert summary["module"] == "rate_cards"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 113
    assert isinstance(summary["status_breakdown"], dict)
    top = RateCardAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = RateCardAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = RateCardAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_rate_cards_exporters() -> None:
    items = [RateCard(id=1, **{'name': 'Rate Cards Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 77, 'secondary_value': 6, 'target_value': 82, 'priority': 2, 'notes': 'Primary operational entry for Rate Cards.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Rate Cards Record Alpha' in json_text
    assert "# Rate Cards Export" in md_text
