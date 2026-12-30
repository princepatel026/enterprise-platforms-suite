"""Analytics and exporter tests for Bookings."""
from __future__ import annotations

from app.analytics.metrics.bookings import FreightBookingAnalytics
from app.domain.models.bookings import FreightBooking
from app.infrastructure.exporters.bookings import export_csv, export_json, export_markdown


def test_bookings_analytics_summary_and_buckets() -> None:
    items = [
        FreightBooking(id=1, **{'name': 'Bookings Record Alpha', 'category': 'freight', 'status': 'active', 'metric_value': 39, 'secondary_value': 8, 'target_value': 44, 'priority': 3, 'notes': 'Primary operational entry for Bookings.'}),
        FreightBooking(id=2, **{'name': 'Bookings Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 17, 'secondary_value': 1, 'target_value': 27, 'priority': 5, 'notes': 'Secondary baseline record for Bookings.'}),
    ]
    summary = FreightBookingAnalytics.summarize(items)
    assert summary["module"] == "bookings"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 56
    assert isinstance(summary["status_breakdown"], dict)
    top = FreightBookingAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = FreightBookingAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = FreightBookingAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_bookings_exporters() -> None:
    items = [FreightBooking(id=1, **{'name': 'Bookings Record Alpha', 'category': 'freight', 'status': 'active', 'metric_value': 39, 'secondary_value': 8, 'target_value': 44, 'priority': 3, 'notes': 'Primary operational entry for Bookings.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Bookings Record Alpha' in json_text
    assert "# Bookings Export" in md_text
