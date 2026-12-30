"""Analytics and exporter tests for Scholarships."""
from __future__ import annotations

from app.analytics.metrics.scholarships import ScholarshipAnalytics
from app.domain.models.scholarships import Scholarship
from app.infrastructure.exporters.scholarships import export_csv, export_json, export_markdown


def test_scholarships_analytics_summary_and_buckets() -> None:
    items = [
        Scholarship(id=1, **{'name': 'Scholarships Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 45, 'secondary_value': 4, 'target_value': 50, 'priority': 1, 'notes': 'Primary operational entry for Scholarships.'}),
        Scholarship(id=2, **{'name': 'Scholarships Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 20, 'secondary_value': 4, 'target_value': 30, 'priority': 3, 'notes': 'Secondary baseline record for Scholarships.'}),
    ]
    summary = ScholarshipAnalytics.summarize(items)
    assert summary["module"] == "scholarships"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 65
    assert isinstance(summary["status_breakdown"], dict)
    top = ScholarshipAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = ScholarshipAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = ScholarshipAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_scholarships_exporters() -> None:
    items = [Scholarship(id=1, **{'name': 'Scholarships Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 45, 'secondary_value': 4, 'target_value': 50, 'priority': 1, 'notes': 'Primary operational entry for Scholarships.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Scholarships Record Alpha' in json_text
    assert "# Scholarships Export" in md_text
