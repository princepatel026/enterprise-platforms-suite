"""Analytics and exporter tests for Postmortems."""
from __future__ import annotations

from app.analytics.metrics.postmortems import PostmortemDocAnalytics
from app.domain.models.postmortems import PostmortemDoc
from app.infrastructure.exporters.postmortems import export_csv, export_json, export_markdown


def test_postmortems_analytics_summary_and_buckets() -> None:
    items = [
        PostmortemDoc(id=1, **{'name': 'Postmortems Record Alpha', 'category': 'reliability', 'status': 'active', 'metric_value': 59, 'secondary_value': 4, 'target_value': 64, 'priority': 3, 'notes': 'Primary operational entry for Postmortems.'}),
        PostmortemDoc(id=2, **{'name': 'Postmortems Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 27, 'secondary_value': 3, 'target_value': 37, 'priority': 5, 'notes': 'Secondary baseline record for Postmortems.'}),
    ]
    summary = PostmortemDocAnalytics.summarize(items)
    assert summary["module"] == "postmortems"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 86
    assert isinstance(summary["status_breakdown"], dict)
    top = PostmortemDocAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = PostmortemDocAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = PostmortemDocAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_postmortems_exporters() -> None:
    items = [PostmortemDoc(id=1, **{'name': 'Postmortems Record Alpha', 'category': 'reliability', 'status': 'active', 'metric_value': 59, 'secondary_value': 4, 'target_value': 64, 'priority': 3, 'notes': 'Primary operational entry for Postmortems.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Postmortems Record Alpha' in json_text
    assert "# Postmortems Export" in md_text
