"""Analytics and exporter tests for Journal Entries."""
from __future__ import annotations

from app.analytics.metrics.journals import JournalBatchAnalytics
from app.domain.models.journals import JournalBatch
from app.infrastructure.exporters.journals import export_csv, export_json, export_markdown


def test_journals_analytics_summary_and_buckets() -> None:
    items = [
        JournalBatch(id=1, **{'name': 'Journal Entries Record Alpha', 'category': 'ledger', 'status': 'active', 'metric_value': 21, 'secondary_value': 6, 'target_value': 26, 'priority': 4, 'notes': 'Primary operational entry for Journal Entries.'}),
        JournalBatch(id=2, **{'name': 'Journal Entries Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 8, 'secondary_value': 4, 'target_value': 18, 'priority': 1, 'notes': 'Secondary baseline record for Journal Entries.'}),
    ]
    summary = JournalBatchAnalytics.summarize(items)
    assert summary["module"] == "journals"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 29
    assert isinstance(summary["status_breakdown"], dict)
    top = JournalBatchAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = JournalBatchAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = JournalBatchAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_journals_exporters() -> None:
    items = [JournalBatch(id=1, **{'name': 'Journal Entries Record Alpha', 'category': 'ledger', 'status': 'active', 'metric_value': 21, 'secondary_value': 6, 'target_value': 26, 'priority': 4, 'notes': 'Primary operational entry for Journal Entries.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Journal Entries Record Alpha' in json_text
    assert "# Journal Entries Export" in md_text
