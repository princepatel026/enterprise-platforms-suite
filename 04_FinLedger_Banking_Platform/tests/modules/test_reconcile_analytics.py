"""Analytics and exporter tests for Reconciliation."""
from __future__ import annotations

from app.analytics.metrics.reconcile import ReconcileJobAnalytics
from app.domain.models.reconcile import ReconcileJob
from app.infrastructure.exporters.reconcile import export_csv, export_json, export_markdown


def test_reconcile_analytics_summary_and_buckets() -> None:
    items = [
        ReconcileJob(id=1, **{'name': 'Reconciliation Record Alpha', 'category': 'accounting', 'status': 'active', 'metric_value': 77, 'secondary_value': 6, 'target_value': 82, 'priority': 2, 'notes': 'Primary operational entry for Reconciliation.'}),
        ReconcileJob(id=2, **{'name': 'Reconciliation Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 36, 'secondary_value': 4, 'target_value': 46, 'priority': 4, 'notes': 'Secondary baseline record for Reconciliation.'}),
    ]
    summary = ReconcileJobAnalytics.summarize(items)
    assert summary["module"] == "reconcile"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 113
    assert isinstance(summary["status_breakdown"], dict)
    top = ReconcileJobAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = ReconcileJobAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = ReconcileJobAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_reconcile_exporters() -> None:
    items = [ReconcileJob(id=1, **{'name': 'Reconciliation Record Alpha', 'category': 'accounting', 'status': 'active', 'metric_value': 77, 'secondary_value': 6, 'target_value': 82, 'priority': 2, 'notes': 'Primary operational entry for Reconciliation.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Reconciliation Record Alpha' in json_text
    assert "# Reconciliation Export" in md_text
