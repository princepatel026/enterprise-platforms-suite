"""Analytics and exporter tests for Runbooks."""
from __future__ import annotations

from app.analytics.metrics.runbooks import OpsRunbookAnalytics
from app.domain.models.runbooks import OpsRunbook
from app.infrastructure.exporters.runbooks import export_csv, export_json, export_markdown


def test_runbooks_analytics_summary_and_buckets() -> None:
    items = [
        OpsRunbook(id=1, **{'name': 'Runbooks Record Alpha', 'category': 'docs', 'status': 'active', 'metric_value': 61, 'secondary_value': 5, 'target_value': 66, 'priority': 4, 'notes': 'Primary operational entry for Runbooks.'}),
        OpsRunbook(id=2, **{'name': 'Runbooks Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 28, 'secondary_value': 4, 'target_value': 38, 'priority': 1, 'notes': 'Secondary baseline record for Runbooks.'}),
    ]
    summary = OpsRunbookAnalytics.summarize(items)
    assert summary["module"] == "runbooks"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 89
    assert isinstance(summary["status_breakdown"], dict)
    top = OpsRunbookAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = OpsRunbookAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = OpsRunbookAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_runbooks_exporters() -> None:
    items = [OpsRunbook(id=1, **{'name': 'Runbooks Record Alpha', 'category': 'docs', 'status': 'active', 'metric_value': 61, 'secondary_value': 5, 'target_value': 66, 'priority': 4, 'notes': 'Primary operational entry for Runbooks.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Runbooks Record Alpha' in json_text
    assert "# Runbooks Export" in md_text
