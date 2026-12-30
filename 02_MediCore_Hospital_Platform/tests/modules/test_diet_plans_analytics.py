"""Analytics and exporter tests for Diet Plans."""
from __future__ import annotations

from app.analytics.metrics.diet_plans import DietOrderAnalytics
from app.domain.models.diet_plans import DietOrder
from app.infrastructure.exporters.diet_plans import export_csv, export_json, export_markdown


def test_diet_plans_analytics_summary_and_buckets() -> None:
    items = [
        DietOrder(id=1, **{'name': 'Diet Plans Record Alpha', 'category': 'wellness', 'status': 'active', 'metric_value': 73, 'secondary_value': 4, 'target_value': 78, 'priority': 5, 'notes': 'Primary operational entry for Diet Plans.'}),
        DietOrder(id=2, **{'name': 'Diet Plans Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 34, 'secondary_value': 2, 'target_value': 44, 'priority': 2, 'notes': 'Secondary baseline record for Diet Plans.'}),
    ]
    summary = DietOrderAnalytics.summarize(items)
    assert summary["module"] == "diet_plans"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 107
    assert isinstance(summary["status_breakdown"], dict)
    top = DietOrderAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = DietOrderAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = DietOrderAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_diet_plans_exporters() -> None:
    items = [DietOrder(id=1, **{'name': 'Diet Plans Record Alpha', 'category': 'wellness', 'status': 'active', 'metric_value': 73, 'secondary_value': 4, 'target_value': 78, 'priority': 5, 'notes': 'Primary operational entry for Diet Plans.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Diet Plans Record Alpha' in json_text
    assert "# Diet Plans Export" in md_text
