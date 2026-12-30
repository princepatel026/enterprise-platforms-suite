"""SQLite repository integration tests for Journal Entries."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.journals import JournalBatch
from app.infrastructure.repositories.journals import SQLiteJournalBatchRepository


def _make_repo(tmp_path) -> SQLiteJournalBatchRepository:
    return SQLiteJournalBatchRepository(DatabaseManager(tmp_path / "journals.db"))


def test_journals_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(JournalBatch(**{'name': 'Journal Entries Record Alpha', 'category': 'ledger', 'status': 'active', 'metric_value': 21, 'secondary_value': 6, 'target_value': 26, 'priority': 4, 'notes': 'Primary operational entry for Journal Entries.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Journal Entries Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_journals_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([JournalBatch(**{'name': 'Journal Entries Record Alpha', 'category': 'ledger', 'status': 'active', 'metric_value': 21, 'secondary_value': 6, 'target_value': 26, 'priority': 4, 'notes': 'Primary operational entry for Journal Entries.'}), JournalBatch(**{'name': 'Journal Entries Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 8, 'secondary_value': 4, 'target_value': 18, 'priority': 1, 'notes': 'Secondary baseline record for Journal Entries.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='journ')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
