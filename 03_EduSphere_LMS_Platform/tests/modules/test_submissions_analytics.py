"""Analytics and exporter tests for Submissions."""
from __future__ import annotations

from app.analytics.metrics.submissions import SubmissionAnalytics
from app.domain.models.submissions import Submission
from app.infrastructure.exporters.submissions import export_csv, export_json, export_markdown


def test_submissions_analytics_summary_and_buckets() -> None:
    items = [
        Submission(id=1, **{'name': 'Submissions Record Alpha', 'category': 'assessment', 'status': 'active', 'metric_value': 27, 'secondary_value': 9, 'target_value': 32, 'priority': 2, 'notes': 'Primary operational entry for Submissions.'}),
        Submission(id=2, **{'name': 'Submissions Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 11, 'secondary_value': 3, 'target_value': 21, 'priority': 4, 'notes': 'Secondary baseline record for Submissions.'}),
    ]
    summary = SubmissionAnalytics.summarize(items)
    assert summary["module"] == "submissions"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 38
    assert isinstance(summary["status_breakdown"], dict)
    top = SubmissionAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = SubmissionAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = SubmissionAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_submissions_exporters() -> None:
    items = [Submission(id=1, **{'name': 'Submissions Record Alpha', 'category': 'assessment', 'status': 'active', 'metric_value': 27, 'secondary_value': 9, 'target_value': 32, 'priority': 2, 'notes': 'Primary operational entry for Submissions.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Submissions Record Alpha' in json_text
    assert "# Submissions Export" in md_text
