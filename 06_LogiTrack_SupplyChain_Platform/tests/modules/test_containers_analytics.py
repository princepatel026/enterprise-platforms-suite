"""Analytics and exporter tests for Containers."""
from __future__ import annotations

from app.analytics.metrics.containers import ContainerUnitAnalytics
from app.domain.models.containers import ContainerUnit
from app.infrastructure.exporters.containers import export_csv, export_json, export_markdown


def test_containers_analytics_summary_and_buckets() -> None:
    items = [
        ContainerUnit(id=1, **{'name': 'Containers Record Alpha', 'category': 'freight', 'status': 'active', 'metric_value': 17, 'secondary_value': 4, 'target_value': 22, 'priority': 2, 'notes': 'Primary operational entry for Containers.'}),
        ContainerUnit(id=2, **{'name': 'Containers Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 6, 'secondary_value': 2, 'target_value': 16, 'priority': 4, 'notes': 'Secondary baseline record for Containers.'}),
    ]
    summary = ContainerUnitAnalytics.summarize(items)
    assert summary["module"] == "containers"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 23
    assert isinstance(summary["status_breakdown"], dict)
    top = ContainerUnitAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = ContainerUnitAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = ContainerUnitAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_containers_exporters() -> None:
    items = [ContainerUnit(id=1, **{'name': 'Containers Record Alpha', 'category': 'freight', 'status': 'active', 'metric_value': 17, 'secondary_value': 4, 'target_value': 22, 'priority': 2, 'notes': 'Primary operational entry for Containers.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Containers Record Alpha' in json_text
    assert "# Containers Export" in md_text
