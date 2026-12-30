"""Analytics and exporter tests for Sterilization."""
from __future__ import annotations

from app.analytics.metrics.sterilization import SterileBatchAnalytics
from app.domain.models.sterilization import SterileBatch
from app.infrastructure.exporters.sterilization import export_csv, export_json, export_markdown


def test_sterilization_analytics_summary_and_buckets() -> None:
    items = [
        SterileBatch(id=1, **{'name': 'Sterilization Record Alpha', 'category': 'operations', 'status': 'active', 'metric_value': 71, 'secondary_value': 3, 'target_value': 76, 'priority': 4, 'notes': 'Primary operational entry for Sterilization.'}),
        SterileBatch(id=2, **{'name': 'Sterilization Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 33, 'secondary_value': 1, 'target_value': 43, 'priority': 1, 'notes': 'Secondary baseline record for Sterilization.'}),
    ]
    summary = SterileBatchAnalytics.summarize(items)
    assert summary["module"] == "sterilization"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 104
    assert isinstance(summary["status_breakdown"], dict)
    top = SterileBatchAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = SterileBatchAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = SterileBatchAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_sterilization_exporters() -> None:
    items = [SterileBatch(id=1, **{'name': 'Sterilization Record Alpha', 'category': 'operations', 'status': 'active', 'metric_value': 71, 'secondary_value': 3, 'target_value': 76, 'priority': 4, 'notes': 'Primary operational entry for Sterilization.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Sterilization Record Alpha' in json_text
    assert "# Sterilization Export" in md_text
