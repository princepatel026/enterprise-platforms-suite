"""Analytics and exporter tests for Med Suppliers."""
from __future__ import annotations

from app.analytics.metrics.suppliers import MedSupplierAnalytics
from app.domain.models.suppliers import MedSupplier
from app.infrastructure.exporters.suppliers import export_csv, export_json, export_markdown


def test_suppliers_analytics_summary_and_buckets() -> None:
    items = [
        MedSupplier(id=1, **{'name': 'Med Suppliers Record Alpha', 'category': 'pharmacy', 'status': 'active', 'metric_value': 89, 'secondary_value': 5, 'target_value': 94, 'priority': 3, 'notes': 'Primary operational entry for Med Suppliers.'}),
        MedSupplier(id=2, **{'name': 'Med Suppliers Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 42, 'secondary_value': 2, 'target_value': 52, 'priority': 5, 'notes': 'Secondary baseline record for Med Suppliers.'}),
    ]
    summary = MedSupplierAnalytics.summarize(items)
    assert summary["module"] == "suppliers"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 131
    assert isinstance(summary["status_breakdown"], dict)
    top = MedSupplierAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = MedSupplierAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = MedSupplierAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_suppliers_exporters() -> None:
    items = [MedSupplier(id=1, **{'name': 'Med Suppliers Record Alpha', 'category': 'pharmacy', 'status': 'active', 'metric_value': 89, 'secondary_value': 5, 'target_value': 94, 'priority': 3, 'notes': 'Primary operational entry for Med Suppliers.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Med Suppliers Record Alpha' in json_text
    assert "# Med Suppliers Export" in md_text
