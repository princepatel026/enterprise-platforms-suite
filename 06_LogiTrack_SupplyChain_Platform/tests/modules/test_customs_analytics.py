"""Analytics and exporter tests for Customs."""
from __future__ import annotations

from app.analytics.metrics.customs import CustomsClearanceAnalytics
from app.domain.models.customs import CustomsClearance
from app.infrastructure.exporters.customs import export_csv, export_json, export_markdown


def test_customs_analytics_summary_and_buckets() -> None:
    items = [
        CustomsClearance(id=1, **{'name': 'Customs Record Alpha', 'category': 'customs', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for Customs.'}),
        CustomsClearance(id=2, **{'name': 'Customs Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 19, 'secondary_value': 3, 'target_value': 29, 'priority': 2, 'notes': 'Secondary baseline record for Customs.'}),
    ]
    summary = CustomsClearanceAnalytics.summarize(items)
    assert summary["module"] == "customs"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 62
    assert isinstance(summary["status_breakdown"], dict)
    top = CustomsClearanceAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = CustomsClearanceAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = CustomsClearanceAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_customs_exporters() -> None:
    items = [CustomsClearance(id=1, **{'name': 'Customs Record Alpha', 'category': 'customs', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for Customs.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Customs Record Alpha' in json_text
    assert "# Customs Export" in md_text
