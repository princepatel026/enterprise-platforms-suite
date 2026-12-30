"""Analytics and exporter tests for Rehab Therapy."""
from __future__ import annotations

from app.analytics.metrics.rehab import RehabSessionAnalytics
from app.domain.models.rehab import RehabSession
from app.infrastructure.exporters.rehab import export_csv, export_json, export_markdown


def test_rehab_analytics_summary_and_buckets() -> None:
    items = [
        RehabSession(id=1, **{'name': 'Rehab Therapy Record Alpha', 'category': 'wellness', 'status': 'active', 'metric_value': 75, 'secondary_value': 5, 'target_value': 80, 'priority': 1, 'notes': 'Primary operational entry for Rehab Therapy.'}),
        RehabSession(id=2, **{'name': 'Rehab Therapy Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 35, 'secondary_value': 3, 'target_value': 45, 'priority': 3, 'notes': 'Secondary baseline record for Rehab Therapy.'}),
    ]
    summary = RehabSessionAnalytics.summarize(items)
    assert summary["module"] == "rehab"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 110
    assert isinstance(summary["status_breakdown"], dict)
    top = RehabSessionAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = RehabSessionAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = RehabSessionAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_rehab_exporters() -> None:
    items = [RehabSession(id=1, **{'name': 'Rehab Therapy Record Alpha', 'category': 'wellness', 'status': 'active', 'metric_value': 75, 'secondary_value': 5, 'target_value': 80, 'priority': 1, 'notes': 'Primary operational entry for Rehab Therapy.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Rehab Therapy Record Alpha' in json_text
    assert "# Rehab Therapy Export" in md_text
