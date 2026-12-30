"""Analytics and exporter tests for Offer Letters."""
from __future__ import annotations

from app.analytics.metrics.offers import OfferLetterAnalytics
from app.domain.models.offers import OfferLetter
from app.infrastructure.exporters.offers import export_csv, export_json, export_markdown


def test_offers_analytics_summary_and_buckets() -> None:
    items = [
        OfferLetter(id=1, **{'name': 'Offer Letters Record Alpha', 'category': 'recruiting', 'status': 'active', 'metric_value': 31, 'secondary_value': 4, 'target_value': 36, 'priority': 4, 'notes': 'Primary operational entry for Offer Letters.'}),
        OfferLetter(id=2, **{'name': 'Offer Letters Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 13, 'secondary_value': 1, 'target_value': 23, 'priority': 1, 'notes': 'Secondary baseline record for Offer Letters.'}),
    ]
    summary = OfferLetterAnalytics.summarize(items)
    assert summary["module"] == "offers"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 44
    assert isinstance(summary["status_breakdown"], dict)
    top = OfferLetterAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = OfferLetterAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = OfferLetterAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_offers_exporters() -> None:
    items = [OfferLetter(id=1, **{'name': 'Offer Letters Record Alpha', 'category': 'recruiting', 'status': 'active', 'metric_value': 31, 'secondary_value': 4, 'target_value': 36, 'priority': 4, 'notes': 'Primary operational entry for Offer Letters.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Offer Letters Record Alpha' in json_text
    assert "# Offer Letters Export" in md_text
