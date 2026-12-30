"""Analytics and exporter tests for Documents."""
from __future__ import annotations

from app.analytics.metrics.documents import StaffDocumentAnalytics
from app.domain.models.documents import StaffDocument
from app.infrastructure.exporters.documents import export_csv, export_json, export_markdown


def test_documents_analytics_summary_and_buckets() -> None:
    items = [
        StaffDocument(id=1, **{'name': 'Documents Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 81, 'secondary_value': 8, 'target_value': 86, 'priority': 4, 'notes': 'Primary operational entry for Documents.'}),
        StaffDocument(id=2, **{'name': 'Documents Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 38, 'secondary_value': 2, 'target_value': 48, 'priority': 1, 'notes': 'Secondary baseline record for Documents.'}),
    ]
    summary = StaffDocumentAnalytics.summarize(items)
    assert summary["module"] == "documents"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 119
    assert isinstance(summary["status_breakdown"], dict)
    top = StaffDocumentAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = StaffDocumentAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = StaffDocumentAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_documents_exporters() -> None:
    items = [StaffDocument(id=1, **{'name': 'Documents Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 81, 'secondary_value': 8, 'target_value': 86, 'priority': 4, 'notes': 'Primary operational entry for Documents.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Documents Record Alpha' in json_text
    assert "# Documents Export" in md_text
