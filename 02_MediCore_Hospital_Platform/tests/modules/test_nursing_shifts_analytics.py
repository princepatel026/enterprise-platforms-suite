"""Analytics and exporter tests for Nursing Shifts."""
from __future__ import annotations

from app.analytics.metrics.nursing_shifts import NursingShiftAnalytics
from app.domain.models.nursing_shifts import NursingShift
from app.infrastructure.exporters.nursing_shifts import export_csv, export_json, export_markdown


def test_nursing_shifts_analytics_summary_and_buckets() -> None:
    items = [
        NursingShift(id=1, **{'name': 'Nursing Shifts Record Alpha', 'category': 'staff', 'status': 'active', 'metric_value': 47, 'secondary_value': 5, 'target_value': 52, 'priority': 2, 'notes': 'Primary operational entry for Nursing Shifts.'}),
        NursingShift(id=2, **{'name': 'Nursing Shifts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 21, 'secondary_value': 1, 'target_value': 31, 'priority': 4, 'notes': 'Secondary baseline record for Nursing Shifts.'}),
    ]
    summary = NursingShiftAnalytics.summarize(items)
    assert summary["module"] == "nursing_shifts"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 68
    assert isinstance(summary["status_breakdown"], dict)
    top = NursingShiftAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = NursingShiftAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = NursingShiftAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_nursing_shifts_exporters() -> None:
    items = [NursingShift(id=1, **{'name': 'Nursing Shifts Record Alpha', 'category': 'staff', 'status': 'active', 'metric_value': 47, 'secondary_value': 5, 'target_value': 52, 'priority': 2, 'notes': 'Primary operational entry for Nursing Shifts.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Nursing Shifts Record Alpha' in json_text
    assert "# Nursing Shifts Export" in md_text
