"""Analytics and exporter tests for Blood Bank."""
from __future__ import annotations

from app.analytics.metrics.blood_bank import BloodUnitAnalytics
from app.domain.models.blood_bank import BloodUnit
from app.infrastructure.exporters.blood_bank import export_csv, export_json, export_markdown


def test_blood_bank_analytics_summary_and_buckets() -> None:
    items = [
        BloodUnit(id=1, **{'name': 'Blood Bank Record Alpha', 'category': 'emergency', 'status': 'active', 'metric_value': 49, 'secondary_value': 6, 'target_value': 54, 'priority': 3, 'notes': 'Primary operational entry for Blood Bank.'}),
        BloodUnit(id=2, **{'name': 'Blood Bank Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 22, 'secondary_value': 2, 'target_value': 32, 'priority': 5, 'notes': 'Secondary baseline record for Blood Bank.'}),
    ]
    summary = BloodUnitAnalytics.summarize(items)
    assert summary["module"] == "blood_bank"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 71
    assert isinstance(summary["status_breakdown"], dict)
    top = BloodUnitAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = BloodUnitAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = BloodUnitAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_blood_bank_exporters() -> None:
    items = [BloodUnit(id=1, **{'name': 'Blood Bank Record Alpha', 'category': 'emergency', 'status': 'active', 'metric_value': 49, 'secondary_value': 6, 'target_value': 54, 'priority': 3, 'notes': 'Primary operational entry for Blood Bank.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Blood Bank Record Alpha' in json_text
    assert "# Blood Bank Export" in md_text
