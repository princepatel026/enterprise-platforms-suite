"""Analytics and exporter tests for Lesson Modules."""
from __future__ import annotations

from app.analytics.metrics.modules import CourseModuleAnalytics
from app.domain.models.modules import CourseModule
from app.infrastructure.exporters.modules import export_csv, export_json, export_markdown


def test_modules_analytics_summary_and_buckets() -> None:
    items = [
        CourseModule(id=1, **{'name': 'Lesson Modules Record Alpha', 'category': 'academics', 'status': 'active', 'metric_value': 23, 'secondary_value': 7, 'target_value': 28, 'priority': 5, 'notes': 'Primary operational entry for Lesson Modules.'}),
        CourseModule(id=2, **{'name': 'Lesson Modules Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 9, 'secondary_value': 1, 'target_value': 19, 'priority': 2, 'notes': 'Secondary baseline record for Lesson Modules.'}),
    ]
    summary = CourseModuleAnalytics.summarize(items)
    assert summary["module"] == "modules"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 32
    assert isinstance(summary["status_breakdown"], dict)
    top = CourseModuleAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = CourseModuleAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = CourseModuleAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_modules_exporters() -> None:
    items = [CourseModule(id=1, **{'name': 'Lesson Modules Record Alpha', 'category': 'academics', 'status': 'active', 'metric_value': 23, 'secondary_value': 7, 'target_value': 28, 'priority': 5, 'notes': 'Primary operational entry for Lesson Modules.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Lesson Modules Record Alpha' in json_text
    assert "# Lesson Modules Export" in md_text
