"""Analytics and exporter tests for Records Vault."""
from __future__ import annotations

from app.analytics.metrics.mortuary import MortuaryRecordAnalytics
from app.domain.models.mortuary import MortuaryRecord
from app.infrastructure.exporters.mortuary import export_csv, export_json, export_markdown


def test_mortuary_analytics_summary_and_buckets() -> None:
    items = [
        MortuaryRecord(id=1, **{'name': 'Records Vault Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 79, 'secondary_value': 7, 'target_value': 84, 'priority': 3, 'notes': 'Primary operational entry for Records Vault.'}),
        MortuaryRecord(id=2, **{'name': 'Records Vault Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 37, 'secondary_value': 1, 'target_value': 47, 'priority': 5, 'notes': 'Secondary baseline record for Records Vault.'}),
    ]
    summary = MortuaryRecordAnalytics.summarize(items)
    assert summary["module"] == "mortuary"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 116
    assert isinstance(summary["status_breakdown"], dict)
    top = MortuaryRecordAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = MortuaryRecordAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = MortuaryRecordAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_mortuary_exporters() -> None:
    items = [MortuaryRecord(id=1, **{'name': 'Records Vault Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 79, 'secondary_value': 7, 'target_value': 84, 'priority': 3, 'notes': 'Primary operational entry for Records Vault.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Records Vault Record Alpha' in json_text
    assert "# Records Vault Export" in md_text
