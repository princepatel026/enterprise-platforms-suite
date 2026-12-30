"""Analytics and exporter tests for DR Tests."""
from __future__ import annotations

from app.analytics.metrics.backups import RecoveryTestAnalytics
from app.domain.models.backups import RecoveryTest
from app.infrastructure.exporters.backups import export_csv, export_json, export_markdown


def test_backups_analytics_summary_and_buckets() -> None:
    items = [
        RecoveryTest(id=1, **{'name': 'DR Tests Record Alpha', 'category': 'resilience', 'status': 'active', 'metric_value': 75, 'secondary_value': 5, 'target_value': 80, 'priority': 1, 'notes': 'Primary operational entry for DR Tests.'}),
        RecoveryTest(id=2, **{'name': 'DR Tests Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 35, 'secondary_value': 3, 'target_value': 45, 'priority': 3, 'notes': 'Secondary baseline record for DR Tests.'}),
    ]
    summary = RecoveryTestAnalytics.summarize(items)
    assert summary["module"] == "backups"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 110
    assert isinstance(summary["status_breakdown"], dict)
    top = RecoveryTestAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = RecoveryTestAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = RecoveryTestAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_backups_exporters() -> None:
    items = [RecoveryTest(id=1, **{'name': 'DR Tests Record Alpha', 'category': 'resilience', 'status': 'active', 'metric_value': 75, 'secondary_value': 5, 'target_value': 80, 'priority': 1, 'notes': 'Primary operational entry for DR Tests.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'DR Tests Record Alpha' in json_text
    assert "# DR Tests Export" in md_text
