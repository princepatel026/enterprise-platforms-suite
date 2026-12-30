"""Analytics and exporter tests for Playbooks."""
from __future__ import annotations

from app.analytics.metrics.playbooks import ResponsePlaybookAnalytics
from app.domain.models.playbooks import ResponsePlaybook
from app.infrastructure.exporters.playbooks import export_csv, export_json, export_markdown


def test_playbooks_analytics_summary_and_buckets() -> None:
    items = [
        ResponsePlaybook(id=1, **{'name': 'Playbooks Record Alpha', 'category': 'response', 'status': 'active', 'metric_value': 35, 'secondary_value': 6, 'target_value': 40, 'priority': 1, 'notes': 'Primary operational entry for Playbooks.'}),
        ResponsePlaybook(id=2, **{'name': 'Playbooks Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 15, 'secondary_value': 3, 'target_value': 25, 'priority': 3, 'notes': 'Secondary baseline record for Playbooks.'}),
    ]
    summary = ResponsePlaybookAnalytics.summarize(items)
    assert summary["module"] == "playbooks"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 50
    assert isinstance(summary["status_breakdown"], dict)
    top = ResponsePlaybookAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = ResponsePlaybookAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = ResponsePlaybookAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_playbooks_exporters() -> None:
    items = [ResponsePlaybook(id=1, **{'name': 'Playbooks Record Alpha', 'category': 'response', 'status': 'active', 'metric_value': 35, 'secondary_value': 6, 'target_value': 40, 'priority': 1, 'notes': 'Primary operational entry for Playbooks.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Playbooks Record Alpha' in json_text
    assert "# Playbooks Export" in md_text
