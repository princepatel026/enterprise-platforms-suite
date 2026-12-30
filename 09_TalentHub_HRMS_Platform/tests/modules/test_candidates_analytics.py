"""Analytics and exporter tests for Candidates."""
from __future__ import annotations

from app.analytics.metrics.candidates import CandidateAnalytics
from app.domain.models.candidates import Candidate
from app.infrastructure.exporters.candidates import export_csv, export_json, export_markdown


def test_candidates_analytics_summary_and_buckets() -> None:
    items = [
        Candidate(id=1, **{'name': 'Candidates Record Alpha', 'category': 'recruiting', 'status': 'active', 'metric_value': 23, 'secondary_value': 7, 'target_value': 28, 'priority': 5, 'notes': 'Primary operational entry for Candidates.'}),
        Candidate(id=2, **{'name': 'Candidates Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 9, 'secondary_value': 1, 'target_value': 19, 'priority': 2, 'notes': 'Secondary baseline record for Candidates.'}),
    ]
    summary = CandidateAnalytics.summarize(items)
    assert summary["module"] == "candidates"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 32
    assert isinstance(summary["status_breakdown"], dict)
    top = CandidateAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = CandidateAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = CandidateAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_candidates_exporters() -> None:
    items = [Candidate(id=1, **{'name': 'Candidates Record Alpha', 'category': 'recruiting', 'status': 'active', 'metric_value': 23, 'secondary_value': 7, 'target_value': 28, 'priority': 5, 'notes': 'Primary operational entry for Candidates.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Candidates Record Alpha' in json_text
    assert "# Candidates Export" in md_text
