"""Analytics and exporter tests for Allergies."""
from __future__ import annotations

from app.analytics.metrics.allergies import AllergyRecordAnalytics
from app.domain.models.allergies import AllergyRecord
from app.infrastructure.exporters.allergies import export_csv, export_json, export_markdown


def test_allergies_analytics_summary_and_buckets() -> None:
    items = [
        AllergyRecord(id=1, **{'name': 'Allergies Record Alpha', 'category': 'clinical', 'status': 'active', 'metric_value': 55, 'secondary_value': 9, 'target_value': 60, 'priority': 1, 'notes': 'Primary operational entry for Allergies.'}),
        AllergyRecord(id=2, **{'name': 'Allergies Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 25, 'secondary_value': 1, 'target_value': 35, 'priority': 3, 'notes': 'Secondary baseline record for Allergies.'}),
    ]
    summary = AllergyRecordAnalytics.summarize(items)
    assert summary["module"] == "allergies"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 80
    assert isinstance(summary["status_breakdown"], dict)
    top = AllergyRecordAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = AllergyRecordAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = AllergyRecordAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_allergies_exporters() -> None:
    items = [AllergyRecord(id=1, **{'name': 'Allergies Record Alpha', 'category': 'clinical', 'status': 'active', 'metric_value': 55, 'secondary_value': 9, 'target_value': 60, 'priority': 1, 'notes': 'Primary operational entry for Allergies.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Allergies Record Alpha' in json_text
    assert "# Allergies Export" in md_text
