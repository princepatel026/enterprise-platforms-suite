"""Analytics and exporter tests for Skill Matrix."""
from __future__ import annotations

from app.analytics.metrics.skills import SkillMatrixAnalytics
from app.domain.models.skills import SkillMatrix
from app.infrastructure.exporters.skills import export_csv, export_json, export_markdown


def test_skills_analytics_summary_and_buckets() -> None:
    items = [
        SkillMatrix(id=1, **{'name': 'Skill Matrix Record Alpha', 'category': 'growth', 'status': 'active', 'metric_value': 73, 'secondary_value': 4, 'target_value': 78, 'priority': 5, 'notes': 'Primary operational entry for Skill Matrix.'}),
        SkillMatrix(id=2, **{'name': 'Skill Matrix Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 34, 'secondary_value': 2, 'target_value': 44, 'priority': 2, 'notes': 'Secondary baseline record for Skill Matrix.'}),
    ]
    summary = SkillMatrixAnalytics.summarize(items)
    assert summary["module"] == "skills"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 107
    assert isinstance(summary["status_breakdown"], dict)
    top = SkillMatrixAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = SkillMatrixAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = SkillMatrixAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_skills_exporters() -> None:
    items = [SkillMatrix(id=1, **{'name': 'Skill Matrix Record Alpha', 'category': 'growth', 'status': 'active', 'metric_value': 73, 'secondary_value': 4, 'target_value': 78, 'priority': 5, 'notes': 'Primary operational entry for Skill Matrix.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Skill Matrix Record Alpha' in json_text
    assert "# Skill Matrix Export" in md_text
