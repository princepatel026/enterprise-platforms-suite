"""Analytics and exporter tests for Risk Register."""
from __future__ import annotations

from app.analytics.metrics.risks import RiskRegisterAnalytics
from app.domain.models.risks import RiskRegister
from app.infrastructure.exporters.risks import export_csv, export_json, export_markdown


def test_risks_analytics_summary_and_buckets() -> None:
    items = [
        RiskRegister(id=1, **{'name': 'Risk Register Record Alpha', 'category': 'governance', 'status': 'active', 'metric_value': 71, 'secondary_value': 3, 'target_value': 76, 'priority': 4, 'notes': 'Primary operational entry for Risk Register.'}),
        RiskRegister(id=2, **{'name': 'Risk Register Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 33, 'secondary_value': 1, 'target_value': 43, 'priority': 1, 'notes': 'Secondary baseline record for Risk Register.'}),
    ]
    summary = RiskRegisterAnalytics.summarize(items)
    assert summary["module"] == "risks"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 104
    assert isinstance(summary["status_breakdown"], dict)
    top = RiskRegisterAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = RiskRegisterAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = RiskRegisterAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_risks_exporters() -> None:
    items = [RiskRegister(id=1, **{'name': 'Risk Register Record Alpha', 'category': 'governance', 'status': 'active', 'metric_value': 71, 'secondary_value': 3, 'target_value': 76, 'priority': 4, 'notes': 'Primary operational entry for Risk Register.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Risk Register Record Alpha' in json_text
    assert "# Risk Register Export" in md_text
