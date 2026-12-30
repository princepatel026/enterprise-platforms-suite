"""SQLite repository integration tests for Capstone Projects."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.projects import CapstoneProject
from app.infrastructure.repositories.projects import SQLiteCapstoneProjectRepository


def _make_repo(tmp_path) -> SQLiteCapstoneProjectRepository:
    return SQLiteCapstoneProjectRepository(DatabaseManager(tmp_path / "projects.db"))


def test_projects_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(CapstoneProject(**{'name': 'Capstone Projects Record Alpha', 'category': 'assessment', 'status': 'active', 'metric_value': 69, 'secondary_value': 9, 'target_value': 74, 'priority': 3, 'notes': 'Primary operational entry for Capstone Projects.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Capstone Projects Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_projects_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([CapstoneProject(**{'name': 'Capstone Projects Record Alpha', 'category': 'assessment', 'status': 'active', 'metric_value': 69, 'secondary_value': 9, 'target_value': 74, 'priority': 3, 'notes': 'Primary operational entry for Capstone Projects.'}), CapstoneProject(**{'name': 'Capstone Projects Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 32, 'secondary_value': 4, 'target_value': 42, 'priority': 5, 'notes': 'Secondary baseline record for Capstone Projects.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='capst')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
