"""SQLite repository integration tests for Controls."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.controls import ComplianceCtrl
from app.infrastructure.repositories.controls import SQLiteComplianceCtrlRepository


def _make_repo(tmp_path) -> SQLiteComplianceCtrlRepository:
    return SQLiteComplianceCtrlRepository(DatabaseManager(tmp_path / "controls.db"))


def test_controls_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(ComplianceCtrl(**{'name': 'Controls Record Alpha', 'category': 'governance', 'status': 'active', 'metric_value': 67, 'secondary_value': 8, 'target_value': 72, 'priority': 2, 'notes': 'Primary operational entry for Controls.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Controls Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_controls_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([ComplianceCtrl(**{'name': 'Controls Record Alpha', 'category': 'governance', 'status': 'active', 'metric_value': 67, 'secondary_value': 8, 'target_value': 72, 'priority': 2, 'notes': 'Primary operational entry for Controls.'}), ComplianceCtrl(**{'name': 'Controls Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 31, 'secondary_value': 3, 'target_value': 41, 'priority': 4, 'notes': 'Secondary baseline record for Controls.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='contr')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
