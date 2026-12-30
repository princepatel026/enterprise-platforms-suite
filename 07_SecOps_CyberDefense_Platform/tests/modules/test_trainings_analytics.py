"""Analytics and exporter tests for Sec Training."""
from __future__ import annotations

from app.analytics.metrics.trainings import SecTrainingAnalytics
from app.domain.models.trainings import SecTraining
from app.infrastructure.exporters.trainings import export_csv, export_json, export_markdown


def test_trainings_analytics_summary_and_buckets() -> None:
    items = [
        SecTraining(id=1, **{'name': 'Sec Training Record Alpha', 'category': 'awareness', 'status': 'active', 'metric_value': 63, 'secondary_value': 6, 'target_value': 68, 'priority': 5, 'notes': 'Primary operational entry for Sec Training.'}),
        SecTraining(id=2, **{'name': 'Sec Training Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 29, 'secondary_value': 1, 'target_value': 39, 'priority': 2, 'notes': 'Secondary baseline record for Sec Training.'}),
    ]
    summary = SecTrainingAnalytics.summarize(items)
    assert summary["module"] == "trainings"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 92
    assert isinstance(summary["status_breakdown"], dict)
    top = SecTrainingAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = SecTrainingAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = SecTrainingAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_trainings_exporters() -> None:
    items = [SecTraining(id=1, **{'name': 'Sec Training Record Alpha', 'category': 'awareness', 'status': 'active', 'metric_value': 63, 'secondary_value': 6, 'target_value': 68, 'priority': 5, 'notes': 'Primary operational entry for Sec Training.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Sec Training Record Alpha' in json_text
    assert "# Sec Training Export" in md_text
