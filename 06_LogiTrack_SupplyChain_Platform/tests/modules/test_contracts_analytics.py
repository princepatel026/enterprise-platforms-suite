"""Analytics and exporter tests for Contracts."""
from __future__ import annotations

from app.analytics.metrics.contracts import CarrierContractAnalytics
from app.domain.models.contracts import CarrierContract
from app.infrastructure.exporters.contracts import export_csv, export_json, export_markdown


def test_contracts_analytics_summary_and_buckets() -> None:
    items = [
        CarrierContract(id=1, **{'name': 'Contracts Record Alpha', 'category': 'procurement', 'status': 'active', 'metric_value': 81, 'secondary_value': 8, 'target_value': 86, 'priority': 4, 'notes': 'Primary operational entry for Contracts.'}),
        CarrierContract(id=2, **{'name': 'Contracts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 38, 'secondary_value': 2, 'target_value': 48, 'priority': 1, 'notes': 'Secondary baseline record for Contracts.'}),
    ]
    summary = CarrierContractAnalytics.summarize(items)
    assert summary["module"] == "contracts"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 119
    assert isinstance(summary["status_breakdown"], dict)
    top = CarrierContractAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = CarrierContractAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = CarrierContractAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_contracts_exporters() -> None:
    items = [CarrierContract(id=1, **{'name': 'Contracts Record Alpha', 'category': 'procurement', 'status': 'active', 'metric_value': 81, 'secondary_value': 8, 'target_value': 86, 'priority': 4, 'notes': 'Primary operational entry for Contracts.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Contracts Record Alpha' in json_text
    assert "# Contracts Export" in md_text
