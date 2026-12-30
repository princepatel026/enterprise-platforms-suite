"""Analytics and exporter tests for Medical Devices."""
from __future__ import annotations

from app.analytics.metrics.equipment import MedicalDeviceAnalytics
from app.domain.models.equipment import MedicalDevice
from app.infrastructure.exporters.equipment import export_csv, export_json, export_markdown


def test_equipment_analytics_summary_and_buckets() -> None:
    items = [
        MedicalDevice(id=1, **{'name': 'Medical Devices Record Alpha', 'category': 'facilities', 'status': 'active', 'metric_value': 69, 'secondary_value': 9, 'target_value': 74, 'priority': 3, 'notes': 'Primary operational entry for Medical Devices.'}),
        MedicalDevice(id=2, **{'name': 'Medical Devices Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 32, 'secondary_value': 4, 'target_value': 42, 'priority': 5, 'notes': 'Secondary baseline record for Medical Devices.'}),
    ]
    summary = MedicalDeviceAnalytics.summarize(items)
    assert summary["module"] == "equipment"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 101
    assert isinstance(summary["status_breakdown"], dict)
    top = MedicalDeviceAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = MedicalDeviceAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = MedicalDeviceAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_equipment_exporters() -> None:
    items = [MedicalDevice(id=1, **{'name': 'Medical Devices Record Alpha', 'category': 'facilities', 'status': 'active', 'metric_value': 69, 'secondary_value': 9, 'target_value': 74, 'priority': 3, 'notes': 'Primary operational entry for Medical Devices.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Medical Devices Record Alpha' in json_text
    assert "# Medical Devices Export" in md_text
