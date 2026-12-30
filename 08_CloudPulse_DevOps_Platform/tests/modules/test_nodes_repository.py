"""SQLite repository integration tests for Worker Nodes."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.nodes import WorkerNode
from app.infrastructure.repositories.nodes import SQLiteWorkerNodeRepository


def _make_repo(tmp_path) -> SQLiteWorkerNodeRepository:
    return SQLiteWorkerNodeRepository(DatabaseManager(tmp_path / "nodes.db"))


def test_nodes_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(WorkerNode(**{'name': 'Worker Nodes Record Alpha', 'category': 'infra', 'status': 'active', 'metric_value': 17, 'secondary_value': 4, 'target_value': 22, 'priority': 2, 'notes': 'Primary operational entry for Worker Nodes.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Worker Nodes Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_nodes_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([WorkerNode(**{'name': 'Worker Nodes Record Alpha', 'category': 'infra', 'status': 'active', 'metric_value': 17, 'secondary_value': 4, 'target_value': 22, 'priority': 2, 'notes': 'Primary operational entry for Worker Nodes.'}), WorkerNode(**{'name': 'Worker Nodes Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 6, 'secondary_value': 2, 'target_value': 16, 'priority': 4, 'notes': 'Secondary baseline record for Worker Nodes.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='worke')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
