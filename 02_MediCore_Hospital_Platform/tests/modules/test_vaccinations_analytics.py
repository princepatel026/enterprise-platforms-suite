"""Analytics and exporter tests for Vaccinations."""
from __future__ import annotations

from app.analytics.metrics.vaccinations import VaccineRecordAnalytics
from app.domain.models.vaccinations import VaccineRecord
from app.infrastructure.exporters.vaccinations import export_csv, export_json, export_markdown


def test_vaccinations_analytics_summary_and_buckets() -> None:
    items = [
        VaccineRecord(id=1, **{'name': 'Vaccinations Record Alpha', 'category': 'preventive', 'status': 'active', 'metric_value': 53, 'secondary_value': 8, 'target_value': 58, 'priority': 5, 'notes': 'Primary operational entry for Vaccinations.'}),
        VaccineRecord(id=2, **{'name': 'Vaccinations Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 24, 'secondary_value': 4, 'target_value': 34, 'priority': 2, 'notes': 'Secondary baseline record for Vaccinations.'}),
    ]
    summary = VaccineRecordAnalytics.summarize(items)
    assert summary["module"] == "vaccinations"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 77
    assert isinstance(summary["status_breakdown"], dict)
    top = VaccineRecordAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = VaccineRecordAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = VaccineRecordAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_vaccinations_exporters() -> None:
    items = [VaccineRecord(id=1, **{'name': 'Vaccinations Record Alpha', 'category': 'preventive', 'status': 'active', 'metric_value': 53, 'secondary_value': 8, 'target_value': 58, 'priority': 5, 'notes': 'Primary operational entry for Vaccinations.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Vaccinations Record Alpha' in json_text
    assert "# Vaccinations Export" in md_text
