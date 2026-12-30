"""Analytics and exporter tests for Signal Timing."""
from __future__ import annotations

from app.analytics.metrics.signals import SignalTimingAnalytics
from app.domain.models.signals import SignalTiming
from app.infrastructure.exporters.signals import export_csv, export_json, export_markdown


def test_signals_analytics_summary_and_buckets() -> None:
    items = [
        SignalTiming(id=1, **{'name': 'Signal Timing Record Alpha', 'category': 'mobility', 'status': 'active', 'metric_value': 25, 'secondary_value': 8, 'target_value': 30, 'priority': 1, 'notes': 'Primary operational entry for Signal Timing.'}),
        SignalTiming(id=2, **{'name': 'Signal Timing Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 10, 'secondary_value': 2, 'target_value': 20, 'priority': 3, 'notes': 'Secondary baseline record for Signal Timing.'}),
    ]
    summary = SignalTimingAnalytics.summarize(items)
    assert summary["module"] == "signals"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 35
    assert isinstance(summary["status_breakdown"], dict)
    top = SignalTimingAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = SignalTimingAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = SignalTimingAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_signals_exporters() -> None:
    items = [SignalTiming(id=1, **{'name': 'Signal Timing Record Alpha', 'category': 'mobility', 'status': 'active', 'metric_value': 25, 'secondary_value': 8, 'target_value': 30, 'priority': 1, 'notes': 'Primary operational entry for Signal Timing.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Signal Timing Record Alpha' in json_text
    assert "# Signal Timing Export" in md_text
