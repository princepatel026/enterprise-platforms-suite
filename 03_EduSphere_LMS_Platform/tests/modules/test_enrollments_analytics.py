"""Analytics and exporter tests for Enrollments."""
from __future__ import annotations

from app.analytics.metrics.enrollments import EnrollmentAnalytics
from app.domain.models.enrollments import Enrollment
from app.infrastructure.exporters.enrollments import export_csv, export_json, export_markdown


def test_enrollments_analytics_summary_and_buckets() -> None:
    items = [
        Enrollment(id=1, **{'name': 'Enrollments Record Alpha', 'category': 'admin', 'status': 'active', 'metric_value': 39, 'secondary_value': 8, 'target_value': 44, 'priority': 3, 'notes': 'Primary operational entry for Enrollments.'}),
        Enrollment(id=2, **{'name': 'Enrollments Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 17, 'secondary_value': 1, 'target_value': 27, 'priority': 5, 'notes': 'Secondary baseline record for Enrollments.'}),
    ]
    summary = EnrollmentAnalytics.summarize(items)
    assert summary["module"] == "enrollments"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 56
    assert isinstance(summary["status_breakdown"], dict)
    top = EnrollmentAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = EnrollmentAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = EnrollmentAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_enrollments_exporters() -> None:
    items = [Enrollment(id=1, **{'name': 'Enrollments Record Alpha', 'category': 'admin', 'status': 'active', 'metric_value': 39, 'secondary_value': 8, 'target_value': 44, 'priority': 3, 'notes': 'Primary operational entry for Enrollments.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Enrollments Record Alpha' in json_text
    assert "# Enrollments Export" in md_text
