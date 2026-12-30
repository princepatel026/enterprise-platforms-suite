"""Analytics and exporter tests for IDS Signatures."""
from __future__ import annotations

from app.analytics.metrics.ids_events import IdsSignatureAnalytics
from app.domain.models.ids_events import IdsSignature
from app.infrastructure.exporters.ids_events import export_csv, export_json, export_markdown


def test_ids_events_analytics_summary_and_buckets() -> None:
    items = [
        IdsSignature(id=1, **{'name': 'IDS Signatures Record Alpha', 'category': 'detection', 'status': 'active', 'metric_value': 29, 'secondary_value': 3, 'target_value': 34, 'priority': 3, 'notes': 'Primary operational entry for IDS Signatures.'}),
        IdsSignature(id=2, **{'name': 'IDS Signatures Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 12, 'secondary_value': 4, 'target_value': 22, 'priority': 5, 'notes': 'Secondary baseline record for IDS Signatures.'}),
    ]
    summary = IdsSignatureAnalytics.summarize(items)
    assert summary["module"] == "ids_events"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 41
    assert isinstance(summary["status_breakdown"], dict)
    top = IdsSignatureAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = IdsSignatureAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = IdsSignatureAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_ids_events_exporters() -> None:
    items = [IdsSignature(id=1, **{'name': 'IDS Signatures Record Alpha', 'category': 'detection', 'status': 'active', 'metric_value': 29, 'secondary_value': 3, 'target_value': 34, 'priority': 3, 'notes': 'Primary operational entry for IDS Signatures.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'IDS Signatures Record Alpha' in json_text
    assert "# IDS Signatures Export" in md_text
