"""Analytics and exporter tests for Prescriptions."""
from __future__ import annotations

from app.analytics.metrics.prescriptions import PrescriptionAnalytics
from app.domain.models.prescriptions import Prescription
from app.infrastructure.exporters.prescriptions import export_csv, export_json, export_markdown


def test_prescriptions_analytics_summary_and_buckets() -> None:
    items = [
        Prescription(id=1, **{'name': 'Prescriptions Record Alpha', 'category': 'pharmacy', 'status': 'active', 'metric_value': 31, 'secondary_value': 4, 'target_value': 36, 'priority': 4, 'notes': 'Primary operational entry for Prescriptions.'}),
        Prescription(id=2, **{'name': 'Prescriptions Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 13, 'secondary_value': 1, 'target_value': 23, 'priority': 1, 'notes': 'Secondary baseline record for Prescriptions.'}),
    ]
    summary = PrescriptionAnalytics.summarize(items)
    assert summary["module"] == "prescriptions"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 44
    assert isinstance(summary["status_breakdown"], dict)
    top = PrescriptionAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = PrescriptionAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = PrescriptionAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_prescriptions_exporters() -> None:
    items = [Prescription(id=1, **{'name': 'Prescriptions Record Alpha', 'category': 'pharmacy', 'status': 'active', 'metric_value': 31, 'secondary_value': 4, 'target_value': 36, 'priority': 4, 'notes': 'Primary operational entry for Prescriptions.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Prescriptions Record Alpha' in json_text
    assert "# Prescriptions Export" in md_text
