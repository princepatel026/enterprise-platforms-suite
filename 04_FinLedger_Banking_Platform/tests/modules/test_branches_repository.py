"""SQLite repository integration tests for Branches."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.branches import BranchOffice
from app.infrastructure.repositories.branches import SQLiteBranchOfficeRepository


def _make_repo(tmp_path) -> SQLiteBranchOfficeRepository:
    return SQLiteBranchOfficeRepository(DatabaseManager(tmp_path / "branches.db"))


def test_branches_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(BranchOffice(**{'name': 'Branches Record Alpha', 'category': 'core', 'status': 'active', 'metric_value': 79, 'secondary_value': 7, 'target_value': 84, 'priority': 3, 'notes': 'Primary operational entry for Branches.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Branches Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_branches_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([BranchOffice(**{'name': 'Branches Record Alpha', 'category': 'core', 'status': 'active', 'metric_value': 79, 'secondary_value': 7, 'target_value': 84, 'priority': 3, 'notes': 'Primary operational entry for Branches.'}), BranchOffice(**{'name': 'Branches Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 37, 'secondary_value': 1, 'target_value': 47, 'priority': 5, 'notes': 'Secondary baseline record for Branches.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='branc')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
