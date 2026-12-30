"""Analytics and exporter tests for Benefit Plans."""
from __future__ import annotations

from app.analytics.metrics.benefits import BenefitPlanAnalytics
from app.domain.models.benefits import BenefitPlan
from app.infrastructure.exporters.benefits import export_csv, export_json, export_markdown


def test_benefits_analytics_summary_and_buckets() -> None:
    items = [
        BenefitPlan(id=1, **{'name': 'Benefit Plans Record Alpha', 'category': 'compensation', 'status': 'active', 'metric_value': 57, 'secondary_value': 3, 'target_value': 62, 'priority': 2, 'notes': 'Primary operational entry for Benefit Plans.'}),
        BenefitPlan(id=2, **{'name': 'Benefit Plans Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 26, 'secondary_value': 2, 'target_value': 36, 'priority': 4, 'notes': 'Secondary baseline record for Benefit Plans.'}),
    ]
    summary = BenefitPlanAnalytics.summarize(items)
    assert summary["module"] == "benefits"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 83
    assert isinstance(summary["status_breakdown"], dict)
    top = BenefitPlanAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = BenefitPlanAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = BenefitPlanAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_benefits_exporters() -> None:
    items = [BenefitPlan(id=1, **{'name': 'Benefit Plans Record Alpha', 'category': 'compensation', 'status': 'active', 'metric_value': 57, 'secondary_value': 3, 'target_value': 62, 'priority': 2, 'notes': 'Primary operational entry for Benefit Plans.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Benefit Plans Record Alpha' in json_text
    assert "# Benefit Plans Export" in md_text
