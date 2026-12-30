"""SQLite repository integration tests for CRM Contacts."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.contacts import Contact
from app.infrastructure.repositories.contacts import SQLiteContactRepository


def _make_repo(tmp_path) -> SQLiteContactRepository:
    return SQLiteContactRepository(DatabaseManager(tmp_path / "contacts.db"))


def test_contacts_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(Contact(**{'name': 'Aarav Sharma', 'category': 'partner', 'status': 'vip', 'interactions': 12, 'score': 92, 'follow_up_days': 7, 'priority': 1, 'notes': 'aarav@example.com'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Aarav Sharma'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_contacts_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([Contact(**{'name': 'Aarav Sharma', 'category': 'partner', 'status': 'vip', 'interactions': 12, 'score': 92, 'follow_up_days': 7, 'priority': 1, 'notes': 'aarav@example.com'}), Contact(**{'name': 'Maya Patel', 'category': 'client', 'status': 'lead', 'interactions': 3, 'score': 68, 'follow_up_days': 14, 'priority': 3, 'notes': 'maya@example.com'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='vip')
    assert len(filtered) >= 1
    searched = repo.list_items(search='aarav')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
