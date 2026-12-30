"""Analytics and exporter tests for Backups."""
from __future__ import annotations

from app.analytics.metrics.backups import BackupJobAnalytics
from app.domain.models.backups import BackupJob
from app.infrastructure.exporters.backups import export_csv, export_json, export_markdown


def test_backups_analytics_summary_and_buckets() -> None:
    items = [
        BackupJob(id=1, **{'name': 'Backups Record Alpha', 'category': 'resilience', 'status': 'active', 'metric_value': 69, 'secondary_value': 9, 'target_value': 74, 'priority': 3, 'notes': 'Primary operational entry for Backups.'}),
        BackupJob(id=2, **{'name': 'Backups Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 32, 'secondary_value': 4, 'target_value': 42, 'priority': 5, 'notes': 'Secondary baseline record for Backups.'}),
    ]
    summary = BackupJobAnalytics.summarize(items)
    assert summary["module"] == "backups"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 101
    assert isinstance(summary["status_breakdown"], dict)
    top = BackupJobAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = BackupJobAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = BackupJobAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_backups_exporters() -> None:
    items = [BackupJob(id=1, **{'name': 'Backups Record Alpha', 'category': 'resilience', 'status': 'active', 'metric_value': 69, 'secondary_value': 9, 'target_value': 74, 'priority': 3, 'notes': 'Primary operational entry for Backups.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Backups Record Alpha' in json_text
    assert "# Backups Export" in md_text
