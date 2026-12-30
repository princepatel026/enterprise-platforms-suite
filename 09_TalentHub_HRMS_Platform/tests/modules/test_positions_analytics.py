"""Analytics and exporter tests for Job Positions."""
from __future__ import annotations

from app.analytics.metrics.positions import JobPositionAnalytics
from app.domain.models.positions import JobPosition
from app.infrastructure.exporters.positions import export_csv, export_json, export_markdown


def test_positions_analytics_summary_and_buckets() -> None:
    items = [
        JobPosition(id=1, **{'name': 'Job Positions Record Alpha', 'category': 'corehr', 'status': 'active', 'metric_value': 19, 'secondary_value': 5, 'target_value': 24, 'priority': 3, 'notes': 'Primary operational entry for Job Positions.'}),
        JobPosition(id=2, **{'name': 'Job Positions Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 7, 'secondary_value': 3, 'target_value': 17, 'priority': 5, 'notes': 'Secondary baseline record for Job Positions.'}),
    ]
    summary = JobPositionAnalytics.summarize(items)
    assert summary["module"] == "positions"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 26
    assert isinstance(summary["status_breakdown"], dict)
    top = JobPositionAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = JobPositionAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = JobPositionAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_positions_exporters() -> None:
    items = [JobPosition(id=1, **{'name': 'Job Positions Record Alpha', 'category': 'corehr', 'status': 'active', 'metric_value': 19, 'secondary_value': 5, 'target_value': 24, 'priority': 3, 'notes': 'Primary operational entry for Job Positions.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Job Positions Record Alpha' in json_text
    assert "# Job Positions Export" in md_text
