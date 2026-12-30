"""Analytics and exporter tests for Portfolios."""
from __future__ import annotations

from app.analytics.metrics.portfolios import AssetPortfolioAnalytics
from app.domain.models.portfolios import AssetPortfolio
from app.infrastructure.exporters.portfolios import export_csv, export_json, export_markdown


def test_portfolios_analytics_summary_and_buckets() -> None:
    items = [
        AssetPortfolio(id=1, **{'name': 'Portfolios Record Alpha', 'category': 'wealth', 'status': 'active', 'metric_value': 59, 'secondary_value': 4, 'target_value': 64, 'priority': 3, 'notes': 'Primary operational entry for Portfolios.'}),
        AssetPortfolio(id=2, **{'name': 'Portfolios Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 27, 'secondary_value': 3, 'target_value': 37, 'priority': 5, 'notes': 'Secondary baseline record for Portfolios.'}),
    ]
    summary = AssetPortfolioAnalytics.summarize(items)
    assert summary["module"] == "portfolios"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 86
    assert isinstance(summary["status_breakdown"], dict)
    top = AssetPortfolioAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = AssetPortfolioAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = AssetPortfolioAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_portfolios_exporters() -> None:
    items = [AssetPortfolio(id=1, **{'name': 'Portfolios Record Alpha', 'category': 'wealth', 'status': 'active', 'metric_value': 59, 'secondary_value': 4, 'target_value': 64, 'priority': 3, 'notes': 'Primary operational entry for Portfolios.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Portfolios Record Alpha' in json_text
    assert "# Portfolios Export" in md_text
