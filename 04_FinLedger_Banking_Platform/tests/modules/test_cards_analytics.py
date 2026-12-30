"""Analytics and exporter tests for Cards."""
from __future__ import annotations

from app.analytics.metrics.cards import PaymentCardAnalytics
from app.domain.models.cards import PaymentCard
from app.infrastructure.exporters.cards import export_csv, export_json, export_markdown


def test_cards_analytics_summary_and_buckets() -> None:
    items = [
        PaymentCard(id=1, **{'name': 'Cards Record Alpha', 'category': 'payments', 'status': 'active', 'metric_value': 25, 'secondary_value': 8, 'target_value': 30, 'priority': 1, 'notes': 'Primary operational entry for Cards.'}),
        PaymentCard(id=2, **{'name': 'Cards Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 10, 'secondary_value': 2, 'target_value': 20, 'priority': 3, 'notes': 'Secondary baseline record for Cards.'}),
    ]
    summary = PaymentCardAnalytics.summarize(items)
    assert summary["module"] == "cards"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 35
    assert isinstance(summary["status_breakdown"], dict)
    top = PaymentCardAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = PaymentCardAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = PaymentCardAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_cards_exporters() -> None:
    items = [PaymentCard(id=1, **{'name': 'Cards Record Alpha', 'category': 'payments', 'status': 'active', 'metric_value': 25, 'secondary_value': 8, 'target_value': 30, 'priority': 1, 'notes': 'Primary operational entry for Cards.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Cards Record Alpha' in json_text
    assert "# Cards Export" in md_text
