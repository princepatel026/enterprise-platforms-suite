"""Analytics and exporter tests for Surgeries."""
from __future__ import annotations

from app.analytics.metrics.surgeries import SurgeryScheduleAnalytics
from app.domain.models.surgeries import SurgerySchedule
from app.infrastructure.exporters.surgeries import export_csv, export_json, export_markdown


def test_surgeries_analytics_summary_and_buckets() -> None:
    items = [
        SurgerySchedule(id=1, **{'name': 'Surgeries Record Alpha', 'category': 'operations', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for Surgeries.'}),
        SurgerySchedule(id=2, **{'name': 'Surgeries Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 19, 'secondary_value': 3, 'target_value': 29, 'priority': 2, 'notes': 'Secondary baseline record for Surgeries.'}),
    ]
    summary = SurgeryScheduleAnalytics.summarize(items)
    assert summary["module"] == "surgeries"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 62
    assert isinstance(summary["status_breakdown"], dict)
    top = SurgeryScheduleAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = SurgeryScheduleAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = SurgeryScheduleAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_surgeries_exporters() -> None:
    items = [SurgerySchedule(id=1, **{'name': 'Surgeries Record Alpha', 'category': 'operations', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for Surgeries.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Surgeries Record Alpha' in json_text
    assert "# Surgeries Export" in md_text
