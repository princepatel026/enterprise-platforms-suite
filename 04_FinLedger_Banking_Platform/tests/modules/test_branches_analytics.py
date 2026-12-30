"""Analytics and exporter tests for Branches."""
from __future__ import annotations

from app.analytics.metrics.branches import BranchOfficeAnalytics
from app.domain.models.branches import BranchOffice
from app.infrastructure.exporters.branches import export_csv, export_json, export_markdown


def test_branches_analytics_summary_and_buckets() -> None:
    items = [
        BranchOffice(id=1, **{'name': 'Branches Record Alpha', 'category': 'core', 'status': 'active', 'metric_value': 79, 'secondary_value': 7, 'target_value': 84, 'priority': 3, 'notes': 'Primary operational entry for Branches.'}),
        BranchOffice(id=2, **{'name': 'Branches Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 37, 'secondary_value': 1, 'target_value': 47, 'priority': 5, 'notes': 'Secondary baseline record for Branches.'}),
    ]
    summary = BranchOfficeAnalytics.summarize(items)
    assert summary["module"] == "branches"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 116
    assert isinstance(summary["status_breakdown"], dict)
    top = BranchOfficeAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = BranchOfficeAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = BranchOfficeAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_branches_exporters() -> None:
    items = [BranchOffice(id=1, **{'name': 'Branches Record Alpha', 'category': 'core', 'status': 'active', 'metric_value': 79, 'secondary_value': 7, 'target_value': 84, 'priority': 3, 'notes': 'Primary operational entry for Branches.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Branches Record Alpha' in json_text
    assert "# Branches Export" in md_text
