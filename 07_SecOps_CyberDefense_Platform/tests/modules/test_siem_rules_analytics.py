"""Analytics and exporter tests for SIEM Rules."""
from __future__ import annotations

from app.analytics.metrics.siem_rules import DetectionRuleAnalytics
from app.domain.models.siem_rules import DetectionRule
from app.infrastructure.exporters.siem_rules import export_csv, export_json, export_markdown


def test_siem_rules_analytics_summary_and_buckets() -> None:
    items = [
        DetectionRule(id=1, **{'name': 'SIEM Rules Record Alpha', 'category': 'siem', 'status': 'active', 'metric_value': 33, 'secondary_value': 5, 'target_value': 38, 'priority': 5, 'notes': 'Primary operational entry for SIEM Rules.'}),
        DetectionRule(id=2, **{'name': 'SIEM Rules Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 14, 'secondary_value': 2, 'target_value': 24, 'priority': 2, 'notes': 'Secondary baseline record for SIEM Rules.'}),
    ]
    summary = DetectionRuleAnalytics.summarize(items)
    assert summary["module"] == "siem_rules"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 47
    assert isinstance(summary["status_breakdown"], dict)
    top = DetectionRuleAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = DetectionRuleAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = DetectionRuleAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_siem_rules_exporters() -> None:
    items = [DetectionRule(id=1, **{'name': 'SIEM Rules Record Alpha', 'category': 'siem', 'status': 'active', 'metric_value': 33, 'secondary_value': 5, 'target_value': 38, 'priority': 5, 'notes': 'Primary operational entry for SIEM Rules.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'SIEM Rules Record Alpha' in json_text
    assert "# SIEM Rules Export" in md_text
