"""Analytics and exporter tests for Telehealth."""
from __future__ import annotations

from app.analytics.metrics.telehealth import TelehealthCallAnalytics
from app.domain.models.telehealth import TelehealthCall
from app.infrastructure.exporters.telehealth import export_csv, export_json, export_markdown


def test_telehealth_analytics_summary_and_buckets() -> None:
    items = [
        TelehealthCall(id=1, **{'name': 'Telehealth Record Alpha', 'category': 'clinical', 'status': 'active', 'metric_value': 67, 'secondary_value': 8, 'target_value': 72, 'priority': 2, 'notes': 'Primary operational entry for Telehealth.'}),
        TelehealthCall(id=2, **{'name': 'Telehealth Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 31, 'secondary_value': 3, 'target_value': 41, 'priority': 4, 'notes': 'Secondary baseline record for Telehealth.'}),
    ]
    summary = TelehealthCallAnalytics.summarize(items)
    assert summary["module"] == "telehealth"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 98
    assert isinstance(summary["status_breakdown"], dict)
    top = TelehealthCallAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = TelehealthCallAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = TelehealthCallAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_telehealth_exporters() -> None:
    items = [TelehealthCall(id=1, **{'name': 'Telehealth Record Alpha', 'category': 'clinical', 'status': 'active', 'metric_value': 67, 'secondary_value': 8, 'target_value': 72, 'priority': 2, 'notes': 'Primary operational entry for Telehealth.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Telehealth Record Alpha' in json_text
    assert "# Telehealth Export" in md_text
