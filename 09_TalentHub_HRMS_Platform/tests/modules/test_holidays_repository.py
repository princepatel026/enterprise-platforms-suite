"""SQLite repository integration tests for Holiday Calendar."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.holidays import HolidayEntry
from app.infrastructure.repositories.holidays import SQLiteHolidayEntryRepository


def _make_repo(tmp_path) -> SQLiteHolidayEntryRepository:
    return SQLiteHolidayEntryRepository(DatabaseManager(tmp_path / "holidays.db"))


def test_holidays_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(HolidayEntry(**{'name': 'Holiday Calendar Record Alpha', 'category': 'time', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for Holiday Calendar.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Holiday Calendar Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_holidays_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([HolidayEntry(**{'name': 'Holiday Calendar Record Alpha', 'category': 'time', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for Holiday Calendar.'}), HolidayEntry(**{'name': 'Holiday Calendar Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 19, 'secondary_value': 3, 'target_value': 29, 'priority': 2, 'notes': 'Secondary baseline record for Holiday Calendar.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='holid')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
