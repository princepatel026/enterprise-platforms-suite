"""Analytics and exporter tests for FX Rates."""
from __future__ import annotations

from app.analytics.metrics.fx_rates import FxRateQuoteAnalytics
from app.domain.models.fx_rates import FxRateQuote
from app.infrastructure.exporters.fx_rates import export_csv, export_json, export_markdown


def test_fx_rates_analytics_summary_and_buckets() -> None:
    items = [
        FxRateQuote(id=1, **{'name': 'FX Rates Record Alpha', 'category': 'treasury', 'status': 'active', 'metric_value': 55, 'secondary_value': 9, 'target_value': 60, 'priority': 1, 'notes': 'Primary operational entry for FX Rates.'}),
        FxRateQuote(id=2, **{'name': 'FX Rates Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 25, 'secondary_value': 1, 'target_value': 35, 'priority': 3, 'notes': 'Secondary baseline record for FX Rates.'}),
    ]
    summary = FxRateQuoteAnalytics.summarize(items)
    assert summary["module"] == "fx_rates"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 80
    assert isinstance(summary["status_breakdown"], dict)
    top = FxRateQuoteAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = FxRateQuoteAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = FxRateQuoteAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_fx_rates_exporters() -> None:
    items = [FxRateQuote(id=1, **{'name': 'FX Rates Record Alpha', 'category': 'treasury', 'status': 'active', 'metric_value': 55, 'secondary_value': 9, 'target_value': 60, 'priority': 1, 'notes': 'Primary operational entry for FX Rates.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'FX Rates Record Alpha' in json_text
    assert "# FX Rates Export" in md_text
