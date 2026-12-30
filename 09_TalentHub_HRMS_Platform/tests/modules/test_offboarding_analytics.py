"""Analytics and exporter tests for Offboarding."""
from __future__ import annotations

from app.analytics.metrics.offboarding import OffboardingTaskAnalytics
from app.domain.models.offboarding import OffboardingTask
from app.infrastructure.exporters.offboarding import export_csv, export_json, export_markdown


def test_offboarding_analytics_summary_and_buckets() -> None:
    items = [
        OffboardingTask(id=1, **{'name': 'Offboarding Record Alpha', 'category': 'lifecycle', 'status': 'active', 'metric_value': 35, 'secondary_value': 6, 'target_value': 40, 'priority': 1, 'notes': 'Primary operational entry for Offboarding.'}),
        OffboardingTask(id=2, **{'name': 'Offboarding Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 15, 'secondary_value': 3, 'target_value': 25, 'priority': 3, 'notes': 'Secondary baseline record for Offboarding.'}),
    ]
    summary = OffboardingTaskAnalytics.summarize(items)
    assert summary["module"] == "offboarding"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 50
    assert isinstance(summary["status_breakdown"], dict)
    top = OffboardingTaskAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = OffboardingTaskAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = OffboardingTaskAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_offboarding_exporters() -> None:
    items = [OffboardingTask(id=1, **{'name': 'Offboarding Record Alpha', 'category': 'lifecycle', 'status': 'active', 'metric_value': 35, 'secondary_value': 6, 'target_value': 40, 'priority': 1, 'notes': 'Primary operational entry for Offboarding.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Offboarding Record Alpha' in json_text
    assert "# Offboarding Export" in md_text
