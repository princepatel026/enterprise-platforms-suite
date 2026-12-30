"""Analytics and exporter tests for Diagnoses."""
from __future__ import annotations

from app.analytics.metrics.diagnoses import DiagnosisEntryAnalytics
from app.domain.models.diagnoses import DiagnosisEntry
from app.infrastructure.exporters.diagnoses import export_csv, export_json, export_markdown


def test_diagnoses_analytics_summary_and_buckets() -> None:
    items = [
        DiagnosisEntry(id=1, **{'name': 'Diagnoses Record Alpha', 'category': 'clinical', 'status': 'active', 'metric_value': 57, 'secondary_value': 3, 'target_value': 62, 'priority': 2, 'notes': 'Primary operational entry for Diagnoses.'}),
        DiagnosisEntry(id=2, **{'name': 'Diagnoses Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 26, 'secondary_value': 2, 'target_value': 36, 'priority': 4, 'notes': 'Secondary baseline record for Diagnoses.'}),
    ]
    summary = DiagnosisEntryAnalytics.summarize(items)
    assert summary["module"] == "diagnoses"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 83
    assert isinstance(summary["status_breakdown"], dict)
    top = DiagnosisEntryAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = DiagnosisEntryAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = DiagnosisEntryAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_diagnoses_exporters() -> None:
    items = [DiagnosisEntry(id=1, **{'name': 'Diagnoses Record Alpha', 'category': 'clinical', 'status': 'active', 'metric_value': 57, 'secondary_value': 3, 'target_value': 62, 'priority': 2, 'notes': 'Primary operational entry for Diagnoses.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Diagnoses Record Alpha' in json_text
    assert "# Diagnoses Export" in md_text
