"""Analytics and exporter tests for Recognition."""
from __future__ import annotations

from app.analytics.metrics.recognition import KudosRecordAnalytics
from app.domain.models.recognition import KudosRecord
from app.infrastructure.exporters.recognition import export_csv, export_json, export_markdown


def test_recognition_analytics_summary_and_buckets() -> None:
    items = [
        KudosRecord(id=1, **{'name': 'Recognition Record Alpha', 'category': 'culture', 'status': 'active', 'metric_value': 67, 'secondary_value': 8, 'target_value': 72, 'priority': 2, 'notes': 'Primary operational entry for Recognition.'}),
        KudosRecord(id=2, **{'name': 'Recognition Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 31, 'secondary_value': 3, 'target_value': 41, 'priority': 4, 'notes': 'Secondary baseline record for Recognition.'}),
    ]
    summary = KudosRecordAnalytics.summarize(items)
    assert summary["module"] == "recognition"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 98
    assert isinstance(summary["status_breakdown"], dict)
    top = KudosRecordAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = KudosRecordAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = KudosRecordAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_recognition_exporters() -> None:
    items = [KudosRecord(id=1, **{'name': 'Recognition Record Alpha', 'category': 'culture', 'status': 'active', 'metric_value': 67, 'secondary_value': 8, 'target_value': 72, 'priority': 2, 'notes': 'Primary operational entry for Recognition.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Recognition Record Alpha' in json_text
    assert "# Recognition Export" in md_text
