"""Analytics and exporter tests for Timetables."""
from __future__ import annotations

from app.analytics.metrics.timetables import TimetableSlotAnalytics
from app.domain.models.timetables import TimetableSlot
from app.infrastructure.exporters.timetables import export_csv, export_json, export_markdown


def test_timetables_analytics_summary_and_buckets() -> None:
    items = [
        TimetableSlot(id=1, **{'name': 'Timetables Record Alpha', 'category': 'campus', 'status': 'active', 'metric_value': 37, 'secondary_value': 7, 'target_value': 42, 'priority': 2, 'notes': 'Primary operational entry for Timetables.'}),
        TimetableSlot(id=2, **{'name': 'Timetables Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 16, 'secondary_value': 4, 'target_value': 26, 'priority': 4, 'notes': 'Secondary baseline record for Timetables.'}),
    ]
    summary = TimetableSlotAnalytics.summarize(items)
    assert summary["module"] == "timetables"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 53
    assert isinstance(summary["status_breakdown"], dict)
    top = TimetableSlotAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = TimetableSlotAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = TimetableSlotAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_timetables_exporters() -> None:
    items = [TimetableSlot(id=1, **{'name': 'Timetables Record Alpha', 'category': 'campus', 'status': 'active', 'metric_value': 37, 'secondary_value': 7, 'target_value': 42, 'priority': 2, 'notes': 'Primary operational entry for Timetables.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Timetables Record Alpha' in json_text
    assert "# Timetables Export" in md_text
