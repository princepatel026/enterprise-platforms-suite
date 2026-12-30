"""Analytics and exporter tests for Artifacts."""
from __future__ import annotations

from app.analytics.metrics.artifacts import ForensicArtifactAnalytics
from app.domain.models.artifacts import ForensicArtifact
from app.infrastructure.exporters.artifacts import export_csv, export_json, export_markdown


def test_artifacts_analytics_summary_and_buckets() -> None:
    items = [
        ForensicArtifact(id=1, **{'name': 'Artifacts Record Alpha', 'category': 'forensics', 'status': 'active', 'metric_value': 39, 'secondary_value': 8, 'target_value': 44, 'priority': 3, 'notes': 'Primary operational entry for Artifacts.'}),
        ForensicArtifact(id=2, **{'name': 'Artifacts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 17, 'secondary_value': 1, 'target_value': 27, 'priority': 5, 'notes': 'Secondary baseline record for Artifacts.'}),
    ]
    summary = ForensicArtifactAnalytics.summarize(items)
    assert summary["module"] == "artifacts"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 56
    assert isinstance(summary["status_breakdown"], dict)
    top = ForensicArtifactAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = ForensicArtifactAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = ForensicArtifactAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_artifacts_exporters() -> None:
    items = [ForensicArtifact(id=1, **{'name': 'Artifacts Record Alpha', 'category': 'forensics', 'status': 'active', 'metric_value': 39, 'secondary_value': 8, 'target_value': 44, 'priority': 3, 'notes': 'Primary operational entry for Artifacts.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Artifacts Record Alpha' in json_text
    assert "# Artifacts Export" in md_text
