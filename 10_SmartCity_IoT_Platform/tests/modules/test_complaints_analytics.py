"""Analytics and exporter tests for Citizen Tickets."""
from __future__ import annotations

from app.analytics.metrics.complaints import CitizenTicketAnalytics
from app.domain.models.complaints import CitizenTicket
from app.infrastructure.exporters.complaints import export_csv, export_json, export_markdown


def test_complaints_analytics_summary_and_buckets() -> None:
    items = [
        CitizenTicket(id=1, **{'name': 'Citizen Tickets Record Alpha', 'category': 'services', 'status': 'active', 'metric_value': 71, 'secondary_value': 3, 'target_value': 76, 'priority': 4, 'notes': 'Primary operational entry for Citizen Tickets.'}),
        CitizenTicket(id=2, **{'name': 'Citizen Tickets Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 33, 'secondary_value': 1, 'target_value': 43, 'priority': 1, 'notes': 'Secondary baseline record for Citizen Tickets.'}),
    ]
    summary = CitizenTicketAnalytics.summarize(items)
    assert summary["module"] == "complaints"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 104
    assert isinstance(summary["status_breakdown"], dict)
    top = CitizenTicketAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = CitizenTicketAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = CitizenTicketAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_complaints_exporters() -> None:
    items = [CitizenTicket(id=1, **{'name': 'Citizen Tickets Record Alpha', 'category': 'services', 'status': 'active', 'metric_value': 71, 'secondary_value': 3, 'target_value': 76, 'priority': 4, 'notes': 'Primary operational entry for Citizen Tickets.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Citizen Tickets Record Alpha' in json_text
    assert "# Citizen Tickets Export" in md_text
