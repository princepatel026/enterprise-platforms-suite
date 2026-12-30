"""Analytics and exporter tests for Capstone Projects."""
from __future__ import annotations

from app.analytics.metrics.projects import CapstoneProjectAnalytics
from app.domain.models.projects import CapstoneProject
from app.infrastructure.exporters.projects import export_csv, export_json, export_markdown


def test_projects_analytics_summary_and_buckets() -> None:
    items = [
        CapstoneProject(id=1, **{'name': 'Capstone Projects Record Alpha', 'category': 'assessment', 'status': 'active', 'metric_value': 69, 'secondary_value': 9, 'target_value': 74, 'priority': 3, 'notes': 'Primary operational entry for Capstone Projects.'}),
        CapstoneProject(id=2, **{'name': 'Capstone Projects Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 32, 'secondary_value': 4, 'target_value': 42, 'priority': 5, 'notes': 'Secondary baseline record for Capstone Projects.'}),
    ]
    summary = CapstoneProjectAnalytics.summarize(items)
    assert summary["module"] == "projects"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 101
    assert isinstance(summary["status_breakdown"], dict)
    top = CapstoneProjectAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = CapstoneProjectAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = CapstoneProjectAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_projects_exporters() -> None:
    items = [CapstoneProject(id=1, **{'name': 'Capstone Projects Record Alpha', 'category': 'assessment', 'status': 'active', 'metric_value': 69, 'secondary_value': 9, 'target_value': 74, 'priority': 3, 'notes': 'Primary operational entry for Capstone Projects.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Capstone Projects Record Alpha' in json_text
    assert "# Capstone Projects Export" in md_text
