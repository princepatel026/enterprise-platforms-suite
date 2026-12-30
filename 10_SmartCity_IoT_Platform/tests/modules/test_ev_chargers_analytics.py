"""Analytics and exporter tests for EV Chargers."""
from __future__ import annotations

from app.analytics.metrics.ev_chargers import EvChargerAnalytics
from app.domain.models.ev_chargers import EvCharger
from app.infrastructure.exporters.ev_chargers import export_csv, export_json, export_markdown


def test_ev_chargers_analytics_summary_and_buckets() -> None:
    items = [
        EvCharger(id=1, **{'name': 'EV Chargers Record Alpha', 'category': 'mobility', 'status': 'active', 'metric_value': 29, 'secondary_value': 3, 'target_value': 34, 'priority': 3, 'notes': 'Primary operational entry for EV Chargers.'}),
        EvCharger(id=2, **{'name': 'EV Chargers Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 12, 'secondary_value': 4, 'target_value': 22, 'priority': 5, 'notes': 'Secondary baseline record for EV Chargers.'}),
    ]
    summary = EvChargerAnalytics.summarize(items)
    assert summary["module"] == "ev_chargers"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 41
    assert isinstance(summary["status_breakdown"], dict)
    top = EvChargerAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = EvChargerAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = EvChargerAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_ev_chargers_exporters() -> None:
    items = [EvCharger(id=1, **{'name': 'EV Chargers Record Alpha', 'category': 'mobility', 'status': 'active', 'metric_value': 29, 'secondary_value': 3, 'target_value': 34, 'priority': 3, 'notes': 'Primary operational entry for EV Chargers.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'EV Chargers Record Alpha' in json_text
    assert "# EV Chargers Export" in md_text
