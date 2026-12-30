"""Analytics and exporter tests for On-Call Shifts."""
from __future__ import annotations

from app.analytics.metrics.escalations import OnCallRotationAnalytics
from app.domain.models.escalations import OnCallRotation
from app.infrastructure.exporters.escalations import export_csv, export_json, export_markdown


def test_escalations_analytics_summary_and_buckets() -> None:
    items = [
        OnCallRotation(id=1, **{'name': 'On-Call Shifts Record Alpha', 'category': 'response', 'status': 'active', 'metric_value': 83, 'secondary_value': 9, 'target_value': 88, 'priority': 5, 'notes': 'Primary operational entry for On-Call Shifts.'}),
        OnCallRotation(id=2, **{'name': 'On-Call Shifts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 39, 'secondary_value': 3, 'target_value': 49, 'priority': 2, 'notes': 'Secondary baseline record for On-Call Shifts.'}),
    ]
    summary = OnCallRotationAnalytics.summarize(items)
    assert summary["module"] == "escalations"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 122
    assert isinstance(summary["status_breakdown"], dict)
    top = OnCallRotationAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = OnCallRotationAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = OnCallRotationAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_escalations_exporters() -> None:
    items = [OnCallRotation(id=1, **{'name': 'On-Call Shifts Record Alpha', 'category': 'response', 'status': 'active', 'metric_value': 83, 'secondary_value': 9, 'target_value': 88, 'priority': 5, 'notes': 'Primary operational entry for On-Call Shifts.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'On-Call Shifts Record Alpha' in json_text
    assert "# On-Call Shifts Export" in md_text
