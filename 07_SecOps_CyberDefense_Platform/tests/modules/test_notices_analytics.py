"""Analytics and exporter tests for Bulletins."""
from __future__ import annotations

from app.analytics.metrics.notices import SecBulletinAnalytics
from app.domain.models.notices import SecBulletin
from app.infrastructure.exporters.notices import export_csv, export_json, export_markdown


def test_notices_analytics_summary_and_buckets() -> None:
    items = [
        SecBulletin(id=1, **{'name': 'Bulletins Record Alpha', 'category': 'platform', 'status': 'active', 'metric_value': 87, 'secondary_value': 4, 'target_value': 92, 'priority': 2, 'notes': 'Primary operational entry for Bulletins.'}),
        SecBulletin(id=2, **{'name': 'Bulletins Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 41, 'secondary_value': 1, 'target_value': 51, 'priority': 4, 'notes': 'Secondary baseline record for Bulletins.'}),
    ]
    summary = SecBulletinAnalytics.summarize(items)
    assert summary["module"] == "notices"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 128
    assert isinstance(summary["status_breakdown"], dict)
    top = SecBulletinAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = SecBulletinAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = SecBulletinAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_notices_exporters() -> None:
    items = [SecBulletin(id=1, **{'name': 'Bulletins Record Alpha', 'category': 'platform', 'status': 'active', 'metric_value': 87, 'secondary_value': 4, 'target_value': 92, 'priority': 2, 'notes': 'Primary operational entry for Bulletins.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Bulletins Record Alpha' in json_text
    assert "# Bulletins Export" in md_text
