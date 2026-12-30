"""Analytics and exporter tests for Bonuses."""
from __future__ import annotations

from app.analytics.metrics.bonuses import BonusAwardAnalytics
from app.domain.models.bonuses import BonusAward
from app.infrastructure.exporters.bonuses import export_csv, export_json, export_markdown


def test_bonuses_analytics_summary_and_buckets() -> None:
    items = [
        BonusAward(id=1, **{'name': 'Bonuses Record Alpha', 'category': 'compensation', 'status': 'active', 'metric_value': 53, 'secondary_value': 8, 'target_value': 58, 'priority': 5, 'notes': 'Primary operational entry for Bonuses.'}),
        BonusAward(id=2, **{'name': 'Bonuses Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 24, 'secondary_value': 4, 'target_value': 34, 'priority': 2, 'notes': 'Secondary baseline record for Bonuses.'}),
    ]
    summary = BonusAwardAnalytics.summarize(items)
    assert summary["module"] == "bonuses"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 77
    assert isinstance(summary["status_breakdown"], dict)
    top = BonusAwardAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = BonusAwardAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = BonusAwardAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_bonuses_exporters() -> None:
    items = [BonusAward(id=1, **{'name': 'Bonuses Record Alpha', 'category': 'compensation', 'status': 'active', 'metric_value': 53, 'secondary_value': 8, 'target_value': 58, 'priority': 5, 'notes': 'Primary operational entry for Bonuses.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Bonuses Record Alpha' in json_text
    assert "# Bonuses Export" in md_text
