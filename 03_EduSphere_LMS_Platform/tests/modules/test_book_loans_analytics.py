"""Analytics and exporter tests for Book Loans."""
from __future__ import annotations

from app.analytics.metrics.book_loans import BookLoanAnalytics
from app.domain.models.book_loans import BookLoan
from app.infrastructure.exporters.book_loans import export_csv, export_json, export_markdown


def test_book_loans_analytics_summary_and_buckets() -> None:
    items = [
        BookLoan(id=1, **{'name': 'Book Loans Record Alpha', 'category': 'library', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for Book Loans.'}),
        BookLoan(id=2, **{'name': 'Book Loans Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 19, 'secondary_value': 3, 'target_value': 29, 'priority': 2, 'notes': 'Secondary baseline record for Book Loans.'}),
    ]
    summary = BookLoanAnalytics.summarize(items)
    assert summary["module"] == "book_loans"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 62
    assert isinstance(summary["status_breakdown"], dict)
    top = BookLoanAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = BookLoanAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = BookLoanAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_book_loans_exporters() -> None:
    items = [BookLoan(id=1, **{'name': 'Book Loans Record Alpha', 'category': 'library', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for Book Loans.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Book Loans Record Alpha' in json_text
    assert "# Book Loans Export" in md_text
