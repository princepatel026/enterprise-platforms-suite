"""Analytics and exporter tests for Environments."""
from __future__ import annotations

from app.analytics.metrics.environments import EnvTargetAnalytics
from app.domain.models.environments import EnvTarget
from app.infrastructure.exporters.environments import export_csv, export_json, export_markdown


def test_environments_analytics_summary_and_buckets() -> None:
    items = [
        EnvTarget(id=1, **{'name': 'Environments Record Alpha', 'category': 'infra', 'status': 'active', 'metric_value': 35, 'secondary_value': 6, 'target_value': 40, 'priority': 1, 'notes': 'Primary operational entry for Environments.'}),
        EnvTarget(id=2, **{'name': 'Environments Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 15, 'secondary_value': 3, 'target_value': 25, 'priority': 3, 'notes': 'Secondary baseline record for Environments.'}),
    ]
    summary = EnvTargetAnalytics.summarize(items)
    assert summary["module"] == "environments"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 50
    assert isinstance(summary["status_breakdown"], dict)
    top = EnvTargetAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = EnvTargetAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = EnvTargetAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_environments_exporters() -> None:
    items = [EnvTarget(id=1, **{'name': 'Environments Record Alpha', 'category': 'infra', 'status': 'active', 'metric_value': 35, 'secondary_value': 6, 'target_value': 40, 'priority': 1, 'notes': 'Primary operational entry for Environments.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Environments Record Alpha' in json_text
    assert "# Environments Export" in md_text
