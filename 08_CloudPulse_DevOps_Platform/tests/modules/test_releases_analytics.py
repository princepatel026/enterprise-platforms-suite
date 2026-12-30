"""Analytics and exporter tests for Releases."""
from __future__ import annotations

from app.analytics.metrics.releases import ReleaseNoteAnalytics
from app.domain.models.releases import ReleaseNote
from app.infrastructure.exporters.releases import export_csv, export_json, export_markdown


def test_releases_analytics_summary_and_buckets() -> None:
    items = [
        ReleaseNote(id=1, **{'name': 'Releases Record Alpha', 'category': 'delivery', 'status': 'active', 'metric_value': 33, 'secondary_value': 5, 'target_value': 38, 'priority': 5, 'notes': 'Primary operational entry for Releases.'}),
        ReleaseNote(id=2, **{'name': 'Releases Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 14, 'secondary_value': 2, 'target_value': 24, 'priority': 2, 'notes': 'Secondary baseline record for Releases.'}),
    ]
    summary = ReleaseNoteAnalytics.summarize(items)
    assert summary["module"] == "releases"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 47
    assert isinstance(summary["status_breakdown"], dict)
    top = ReleaseNoteAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = ReleaseNoteAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = ReleaseNoteAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_releases_exporters() -> None:
    items = [ReleaseNote(id=1, **{'name': 'Releases Record Alpha', 'category': 'delivery', 'status': 'active', 'metric_value': 33, 'secondary_value': 5, 'target_value': 38, 'priority': 5, 'notes': 'Primary operational entry for Releases.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Releases Record Alpha' in json_text
    assert "# Releases Export" in md_text
