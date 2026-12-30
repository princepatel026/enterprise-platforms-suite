"""Analytics and exporter tests for Git Repositories."""
from __future__ import annotations

from app.analytics.metrics.repos import GitRepoMetaAnalytics
from app.domain.models.repos import GitRepoMeta
from app.infrastructure.exporters.repos import export_csv, export_json, export_markdown


def test_repos_analytics_summary_and_buckets() -> None:
    items = [
        GitRepoMeta(id=1, **{'name': 'Git Repositories Record Alpha', 'category': 'delivery', 'status': 'active', 'metric_value': 77, 'secondary_value': 6, 'target_value': 82, 'priority': 2, 'notes': 'Primary operational entry for Git Repositories.'}),
        GitRepoMeta(id=2, **{'name': 'Git Repositories Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 36, 'secondary_value': 4, 'target_value': 46, 'priority': 4, 'notes': 'Secondary baseline record for Git Repositories.'}),
    ]
    summary = GitRepoMetaAnalytics.summarize(items)
    assert summary["module"] == "repos"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 113
    assert isinstance(summary["status_breakdown"], dict)
    top = GitRepoMetaAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = GitRepoMetaAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = GitRepoMetaAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_repos_exporters() -> None:
    items = [GitRepoMeta(id=1, **{'name': 'Git Repositories Record Alpha', 'category': 'delivery', 'status': 'active', 'metric_value': 77, 'secondary_value': 6, 'target_value': 82, 'priority': 2, 'notes': 'Primary operational entry for Git Repositories.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Git Repositories Record Alpha' in json_text
    assert "# Git Repositories Export" in md_text
