"""Analytics and exporter tests for Addresses."""
from __future__ import annotations

from app.analytics.metrics.addresses import AddressBookAnalytics
from app.domain.models.addresses import AddressBook
from app.infrastructure.exporters.addresses import export_csv, export_json, export_markdown


def test_addresses_analytics_summary_and_buckets() -> None:
    items = [
        AddressBook(id=1, **{'name': 'Addresses Record Alpha', 'category': 'crm', 'status': 'active', 'metric_value': 29, 'secondary_value': 3, 'target_value': 34, 'priority': 3, 'notes': 'Primary operational entry for Addresses.'}),
        AddressBook(id=2, **{'name': 'Addresses Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 12, 'secondary_value': 4, 'target_value': 22, 'priority': 5, 'notes': 'Secondary baseline record for Addresses.'}),
    ]
    summary = AddressBookAnalytics.summarize(items)
    assert summary["module"] == "addresses"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 41
    assert isinstance(summary["status_breakdown"], dict)
    top = AddressBookAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = AddressBookAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = AddressBookAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_addresses_exporters() -> None:
    items = [AddressBook(id=1, **{'name': 'Addresses Record Alpha', 'category': 'crm', 'status': 'active', 'metric_value': 29, 'secondary_value': 3, 'target_value': 34, 'priority': 3, 'notes': 'Primary operational entry for Addresses.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Addresses Record Alpha' in json_text
    assert "# Addresses Export" in md_text
