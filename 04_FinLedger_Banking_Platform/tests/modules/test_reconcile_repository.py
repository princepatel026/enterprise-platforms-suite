"""SQLite repository integration tests for Reconciliation."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.reconcile import ReconcileJob
from app.infrastructure.repositories.reconcile import SQLiteReconcileJobRepository


def _make_repo(tmp_path) -> SQLiteReconcileJobRepository:
    return SQLiteReconcileJobRepository(DatabaseManager(tmp_path / "reconcile.db"))


def test_reconcile_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(ReconcileJob(**{'name': 'Reconciliation Record Alpha', 'category': 'accounting', 'status': 'active', 'metric_value': 77, 'secondary_value': 6, 'target_value': 82, 'priority': 2, 'notes': 'Primary operational entry for Reconciliation.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Reconciliation Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_reconcile_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([ReconcileJob(**{'name': 'Reconciliation Record Alpha', 'category': 'accounting', 'status': 'active', 'metric_value': 77, 'secondary_value': 6, 'target_value': 82, 'priority': 2, 'notes': 'Primary operational entry for Reconciliation.'}), ReconcileJob(**{'name': 'Reconciliation Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 36, 'secondary_value': 4, 'target_value': 46, 'priority': 4, 'notes': 'Secondary baseline record for Reconciliation.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='recon')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
