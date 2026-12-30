"""SQLite repository integration tests for Git Repositories."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.repos import GitRepoMeta
from app.infrastructure.repositories.repos import SQLiteGitRepoMetaRepository


def _make_repo(tmp_path) -> SQLiteGitRepoMetaRepository:
    return SQLiteGitRepoMetaRepository(DatabaseManager(tmp_path / "repos.db"))


def test_repos_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(GitRepoMeta(**{'name': 'Git Repositories Record Alpha', 'category': 'delivery', 'status': 'active', 'metric_value': 77, 'secondary_value': 6, 'target_value': 82, 'priority': 2, 'notes': 'Primary operational entry for Git Repositories.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Git Repositories Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_repos_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([GitRepoMeta(**{'name': 'Git Repositories Record Alpha', 'category': 'delivery', 'status': 'active', 'metric_value': 77, 'secondary_value': 6, 'target_value': 82, 'priority': 2, 'notes': 'Primary operational entry for Git Repositories.'}), GitRepoMeta(**{'name': 'Git Repositories Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 36, 'secondary_value': 4, 'target_value': 46, 'priority': 4, 'notes': 'Secondary baseline record for Git Repositories.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='git r')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
