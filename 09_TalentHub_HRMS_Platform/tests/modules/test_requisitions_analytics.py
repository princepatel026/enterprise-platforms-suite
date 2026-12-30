"""Analytics and exporter tests for Requisitions."""
from __future__ import annotations

from app.analytics.metrics.requisitions import JobRequisitionAnalytics
from app.domain.models.requisitions import JobRequisition
from app.infrastructure.exporters.requisitions import export_csv, export_json, export_markdown


def test_requisitions_analytics_summary_and_buckets() -> None:
    items = [
        JobRequisition(id=1, **{'name': 'Requisitions Record Alpha', 'category': 'recruiting', 'status': 'active', 'metric_value': 25, 'secondary_value': 8, 'target_value': 30, 'priority': 1, 'notes': 'Primary operational entry for Requisitions.'}),
        JobRequisition(id=2, **{'name': 'Requisitions Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 10, 'secondary_value': 2, 'target_value': 20, 'priority': 3, 'notes': 'Secondary baseline record for Requisitions.'}),
    ]
    summary = JobRequisitionAnalytics.summarize(items)
    assert summary["module"] == "requisitions"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 35
    assert isinstance(summary["status_breakdown"], dict)
    top = JobRequisitionAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = JobRequisitionAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = JobRequisitionAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_requisitions_exporters() -> None:
    items = [JobRequisition(id=1, **{'name': 'Requisitions Record Alpha', 'category': 'recruiting', 'status': 'active', 'metric_value': 25, 'secondary_value': 8, 'target_value': 30, 'priority': 1, 'notes': 'Primary operational entry for Requisitions.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Requisitions Record Alpha' in json_text
    assert "# Requisitions Export" in md_text
