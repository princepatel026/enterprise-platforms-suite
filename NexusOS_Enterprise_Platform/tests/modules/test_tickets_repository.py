"""SQLite repository integration tests for Support Helpdesk."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.tickets import SupportTicket
from app.infrastructure.repositories.tickets import SQLiteSupportTicketRepository


def _make_repo(tmp_path) -> SQLiteSupportTicketRepository:
    return SQLiteSupportTicketRepository(DatabaseManager(tmp_path / "tickets.db"))


def test_tickets_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(SupportTicket(**{'name': 'Export timeout on large DB', 'category': 'bug', 'status': 'triaged', 'response_minutes': 22, 'comments_count': 4, 'sla_minutes': 60, 'priority': 1, 'notes': 'Streaming fix queued'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Export timeout on large DB'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_tickets_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([SupportTicket(**{'name': 'Export timeout on large DB', 'category': 'bug', 'status': 'triaged', 'response_minutes': 22, 'comments_count': 4, 'sla_minutes': 60, 'priority': 1, 'notes': 'Streaming fix queued'}), SupportTicket(**{'name': 'Add dark mode contrast option', 'category': 'feature', 'status': 'open', 'response_minutes': 45, 'comments_count': 1, 'sla_minutes': 240, 'priority': 4, 'notes': 'UX backlog'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='triaged')
    assert len(filtered) >= 1
    searched = repo.list_items(search='expor')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
