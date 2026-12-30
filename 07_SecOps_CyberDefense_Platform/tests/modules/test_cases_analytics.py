"""Analytics and exporter tests for Investigations."""
from __future__ import annotations

from app.analytics.metrics.cases import InvestigationCaseAnalytics
from app.domain.models.cases import InvestigationCase
from app.infrastructure.exporters.cases import export_csv, export_json, export_markdown


def test_cases_analytics_summary_and_buckets() -> None:
    items = [
        InvestigationCase(id=1, **{'name': 'Investigations Record Alpha', 'category': 'response', 'status': 'active', 'metric_value': 37, 'secondary_value': 7, 'target_value': 42, 'priority': 2, 'notes': 'Primary operational entry for Investigations.'}),
        InvestigationCase(id=2, **{'name': 'Investigations Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 16, 'secondary_value': 4, 'target_value': 26, 'priority': 4, 'notes': 'Secondary baseline record for Investigations.'}),
    ]
    summary = InvestigationCaseAnalytics.summarize(items)
    assert summary["module"] == "cases"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 53
    assert isinstance(summary["status_breakdown"], dict)
    top = InvestigationCaseAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = InvestigationCaseAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = InvestigationCaseAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_cases_exporters() -> None:
    items = [InvestigationCase(id=1, **{'name': 'Investigations Record Alpha', 'category': 'response', 'status': 'active', 'metric_value': 37, 'secondary_value': 7, 'target_value': 42, 'priority': 2, 'notes': 'Primary operational entry for Investigations.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Investigations Record Alpha' in json_text
    assert "# Investigations Export" in md_text
