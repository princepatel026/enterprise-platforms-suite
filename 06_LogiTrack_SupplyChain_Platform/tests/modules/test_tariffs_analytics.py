"""Analytics and exporter tests for Tariff Codes."""
from __future__ import annotations

from app.analytics.metrics.tariffs import TariffCodeAnalytics
from app.domain.models.tariffs import TariffCode
from app.infrastructure.exporters.tariffs import export_csv, export_json, export_markdown


def test_tariffs_analytics_summary_and_buckets() -> None:
    items = [
        TariffCode(id=1, **{'name': 'Tariff Codes Record Alpha', 'category': 'customs', 'status': 'active', 'metric_value': 45, 'secondary_value': 4, 'target_value': 50, 'priority': 1, 'notes': 'Primary operational entry for Tariff Codes.'}),
        TariffCode(id=2, **{'name': 'Tariff Codes Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 20, 'secondary_value': 4, 'target_value': 30, 'priority': 3, 'notes': 'Secondary baseline record for Tariff Codes.'}),
    ]
    summary = TariffCodeAnalytics.summarize(items)
    assert summary["module"] == "tariffs"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 65
    assert isinstance(summary["status_breakdown"], dict)
    top = TariffCodeAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = TariffCodeAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = TariffCodeAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_tariffs_exporters() -> None:
    items = [TariffCode(id=1, **{'name': 'Tariff Codes Record Alpha', 'category': 'customs', 'status': 'active', 'metric_value': 45, 'secondary_value': 4, 'target_value': 50, 'priority': 1, 'notes': 'Primary operational entry for Tariff Codes.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Tariff Codes Record Alpha' in json_text
    assert "# Tariff Codes Export" in md_text
