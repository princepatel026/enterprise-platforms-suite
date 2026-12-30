"""SQLite repository integration tests for Refunds."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.refunds import RefundRequest
from app.infrastructure.repositories.refunds import SQLiteRefundRequestRepository


def _make_repo(tmp_path) -> SQLiteRefundRequestRepository:
    return SQLiteRefundRequestRepository(DatabaseManager(tmp_path / "refunds.db"))


def test_refunds_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(RefundRequest(**{'name': 'Refunds Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 41, 'secondary_value': 9, 'target_value': 46, 'priority': 4, 'notes': 'Primary operational entry for Refunds.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Refunds Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_refunds_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([RefundRequest(**{'name': 'Refunds Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 41, 'secondary_value': 9, 'target_value': 46, 'priority': 4, 'notes': 'Primary operational entry for Refunds.'}), RefundRequest(**{'name': 'Refunds Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 18, 'secondary_value': 2, 'target_value': 28, 'priority': 1, 'notes': 'Secondary baseline record for Refunds.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='refun')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
