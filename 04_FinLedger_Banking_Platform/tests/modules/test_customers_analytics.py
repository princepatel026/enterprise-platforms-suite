"""Analytics and exporter tests for Customers."""
from __future__ import annotations

from app.analytics.metrics.customers import BankCustomerAnalytics
from app.domain.models.customers import BankCustomer
from app.infrastructure.exporters.customers import export_csv, export_json, export_markdown


def test_customers_analytics_summary_and_buckets() -> None:
    items = [
        BankCustomer(id=1, **{'name': 'Customers Record Alpha', 'category': 'core', 'status': 'active', 'metric_value': 17, 'secondary_value': 4, 'target_value': 22, 'priority': 2, 'notes': 'Primary operational entry for Customers.'}),
        BankCustomer(id=2, **{'name': 'Customers Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 6, 'secondary_value': 2, 'target_value': 16, 'priority': 4, 'notes': 'Secondary baseline record for Customers.'}),
    ]
    summary = BankCustomerAnalytics.summarize(items)
    assert summary["module"] == "customers"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 23
    assert isinstance(summary["status_breakdown"], dict)
    top = BankCustomerAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = BankCustomerAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = BankCustomerAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_customers_exporters() -> None:
    items = [BankCustomer(id=1, **{'name': 'Customers Record Alpha', 'category': 'core', 'status': 'active', 'metric_value': 17, 'secondary_value': 4, 'target_value': 22, 'priority': 2, 'notes': 'Primary operational entry for Customers.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Customers Record Alpha' in json_text
    assert "# Customers Export" in md_text
