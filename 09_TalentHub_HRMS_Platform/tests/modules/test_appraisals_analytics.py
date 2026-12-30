"""Analytics and exporter tests for Appraisals."""
from __future__ import annotations

from app.analytics.metrics.appraisals import AppraisalCycleAnalytics
from app.domain.models.appraisals import AppraisalCycle
from app.infrastructure.exporters.appraisals import export_csv, export_json, export_markdown


def test_appraisals_analytics_summary_and_buckets() -> None:
    items = [
        AppraisalCycle(id=1, **{'name': 'Appraisals Record Alpha', 'category': 'performance', 'status': 'active', 'metric_value': 63, 'secondary_value': 6, 'target_value': 68, 'priority': 5, 'notes': 'Primary operational entry for Appraisals.'}),
        AppraisalCycle(id=2, **{'name': 'Appraisals Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 29, 'secondary_value': 1, 'target_value': 39, 'priority': 2, 'notes': 'Secondary baseline record for Appraisals.'}),
    ]
    summary = AppraisalCycleAnalytics.summarize(items)
    assert summary["module"] == "appraisals"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 92
    assert isinstance(summary["status_breakdown"], dict)
    top = AppraisalCycleAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = AppraisalCycleAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = AppraisalCycleAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_appraisals_exporters() -> None:
    items = [AppraisalCycle(id=1, **{'name': 'Appraisals Record Alpha', 'category': 'performance', 'status': 'active', 'metric_value': 63, 'secondary_value': 6, 'target_value': 68, 'priority': 5, 'notes': 'Primary operational entry for Appraisals.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Appraisals Record Alpha' in json_text
    assert "# Appraisals Export" in md_text
