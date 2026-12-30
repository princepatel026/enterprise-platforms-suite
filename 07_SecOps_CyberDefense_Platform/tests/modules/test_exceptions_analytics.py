"""Analytics and exporter tests for Exceptions."""
from __future__ import annotations

from app.analytics.metrics.exceptions import PolicyExceptionAnalytics
from app.domain.models.exceptions import PolicyException
from app.infrastructure.exporters.exceptions import export_csv, export_json, export_markdown


def test_exceptions_analytics_summary_and_buckets() -> None:
    items = [
        PolicyException(id=1, **{'name': 'Exceptions Record Alpha', 'category': 'governance', 'status': 'active', 'metric_value': 73, 'secondary_value': 4, 'target_value': 78, 'priority': 5, 'notes': 'Primary operational entry for Exceptions.'}),
        PolicyException(id=2, **{'name': 'Exceptions Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 34, 'secondary_value': 2, 'target_value': 44, 'priority': 2, 'notes': 'Secondary baseline record for Exceptions.'}),
    ]
    summary = PolicyExceptionAnalytics.summarize(items)
    assert summary["module"] == "exceptions"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 107
    assert isinstance(summary["status_breakdown"], dict)
    top = PolicyExceptionAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = PolicyExceptionAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = PolicyExceptionAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_exceptions_exporters() -> None:
    items = [PolicyException(id=1, **{'name': 'Exceptions Record Alpha', 'category': 'governance', 'status': 'active', 'metric_value': 73, 'secondary_value': 4, 'target_value': 78, 'priority': 5, 'notes': 'Primary operational entry for Exceptions.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Exceptions Record Alpha' in json_text
    assert "# Exceptions Export" in md_text
