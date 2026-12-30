"""Analytics and exporter tests for Counseling."""
from __future__ import annotations

from app.analytics.metrics.counseling import CounselingNoteAnalytics
from app.domain.models.counseling import CounselingNote
from app.infrastructure.exporters.counseling import export_csv, export_json, export_markdown


def test_counseling_analytics_summary_and_buckets() -> None:
    items = [
        CounselingNote(id=1, **{'name': 'Counseling Record Alpha', 'category': 'wellness', 'status': 'active', 'metric_value': 77, 'secondary_value': 6, 'target_value': 82, 'priority': 2, 'notes': 'Primary operational entry for Counseling.'}),
        CounselingNote(id=2, **{'name': 'Counseling Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 36, 'secondary_value': 4, 'target_value': 46, 'priority': 4, 'notes': 'Secondary baseline record for Counseling.'}),
    ]
    summary = CounselingNoteAnalytics.summarize(items)
    assert summary["module"] == "counseling"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 113
    assert isinstance(summary["status_breakdown"], dict)
    top = CounselingNoteAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = CounselingNoteAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = CounselingNoteAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_counseling_exporters() -> None:
    items = [CounselingNote(id=1, **{'name': 'Counseling Record Alpha', 'category': 'wellness', 'status': 'active', 'metric_value': 77, 'secondary_value': 6, 'target_value': 82, 'priority': 2, 'notes': 'Primary operational entry for Counseling.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Counseling Record Alpha' in json_text
    assert "# Counseling Export" in md_text
