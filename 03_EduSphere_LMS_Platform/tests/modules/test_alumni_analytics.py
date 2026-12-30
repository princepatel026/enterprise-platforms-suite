"""Analytics and exporter tests for Alumni Network."""
from __future__ import annotations

from app.analytics.metrics.alumni import AlumniProfileAnalytics
from app.domain.models.alumni import AlumniProfile
from app.infrastructure.exporters.alumni import export_csv, export_json, export_markdown


def test_alumni_analytics_summary_and_buckets() -> None:
    items = [
        AlumniProfile(id=1, **{'name': 'Alumni Network Record Alpha', 'category': 'career', 'status': 'active', 'metric_value': 63, 'secondary_value': 6, 'target_value': 68, 'priority': 5, 'notes': 'Primary operational entry for Alumni Network.'}),
        AlumniProfile(id=2, **{'name': 'Alumni Network Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 29, 'secondary_value': 1, 'target_value': 39, 'priority': 2, 'notes': 'Secondary baseline record for Alumni Network.'}),
    ]
    summary = AlumniProfileAnalytics.summarize(items)
    assert summary["module"] == "alumni"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 92
    assert isinstance(summary["status_breakdown"], dict)
    top = AlumniProfileAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = AlumniProfileAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = AlumniProfileAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_alumni_exporters() -> None:
    items = [AlumniProfile(id=1, **{'name': 'Alumni Network Record Alpha', 'category': 'career', 'status': 'active', 'metric_value': 63, 'secondary_value': 6, 'target_value': 68, 'priority': 5, 'notes': 'Primary operational entry for Alumni Network.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Alumni Network Record Alpha' in json_text
    assert "# Alumni Network Export" in md_text
