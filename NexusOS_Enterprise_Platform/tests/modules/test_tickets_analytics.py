"""Analytics and exporter tests for Support Helpdesk."""
from __future__ import annotations

from app.analytics.metrics.tickets import SupportTicketAnalytics
from app.domain.models.tickets import SupportTicket
from app.infrastructure.exporters.tickets import export_csv, export_json, export_markdown


def test_tickets_analytics_summary_and_buckets() -> None:
    items = [
        SupportTicket(id=1, **{'name': 'Export timeout on large DB', 'category': 'bug', 'status': 'triaged', 'response_minutes': 22, 'comments_count': 4, 'sla_minutes': 60, 'priority': 1, 'notes': 'Streaming fix queued'}),
        SupportTicket(id=2, **{'name': 'Add dark mode contrast option', 'category': 'feature', 'status': 'open', 'response_minutes': 45, 'comments_count': 1, 'sla_minutes': 240, 'priority': 4, 'notes': 'UX backlog'}),
    ]
    summary = SupportTicketAnalytics.summarize(items)
    assert summary["module"] == "tickets"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 67
    assert isinstance(summary["status_breakdown"], dict)
    top = SupportTicketAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = SupportTicketAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = SupportTicketAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_tickets_exporters() -> None:
    items = [SupportTicket(id=1, **{'name': 'Export timeout on large DB', 'category': 'bug', 'status': 'triaged', 'response_minutes': 22, 'comments_count': 4, 'sla_minutes': 60, 'priority': 1, 'notes': 'Streaming fix queued'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Export timeout on large DB' in json_text
    assert "# Support Helpdesk Export" in md_text
