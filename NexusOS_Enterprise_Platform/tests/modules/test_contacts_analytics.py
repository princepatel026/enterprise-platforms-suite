"""Analytics and exporter tests for CRM Contacts."""
from __future__ import annotations

from app.analytics.metrics.contacts import ContactAnalytics
from app.domain.models.contacts import Contact
from app.infrastructure.exporters.contacts import export_csv, export_json, export_markdown


def test_contacts_analytics_summary_and_buckets() -> None:
    items = [
        Contact(id=1, **{'name': 'Aarav Sharma', 'category': 'partner', 'status': 'vip', 'interactions': 12, 'score': 92, 'follow_up_days': 7, 'priority': 1, 'notes': 'aarav@example.com'}),
        Contact(id=2, **{'name': 'Maya Patel', 'category': 'client', 'status': 'lead', 'interactions': 3, 'score': 68, 'follow_up_days': 14, 'priority': 3, 'notes': 'maya@example.com'}),
    ]
    summary = ContactAnalytics.summarize(items)
    assert summary["module"] == "contacts"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 15
    assert isinstance(summary["status_breakdown"], dict)
    top = ContactAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = ContactAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = ContactAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_contacts_exporters() -> None:
    items = [Contact(id=1, **{'name': 'Aarav Sharma', 'category': 'partner', 'status': 'vip', 'interactions': 12, 'score': 92, 'follow_up_days': 7, 'priority': 1, 'notes': 'aarav@example.com'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Aarav Sharma' in json_text
    assert "# CRM Contacts Export" in md_text
