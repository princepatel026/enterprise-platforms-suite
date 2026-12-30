"""SQLite repository integration tests for Risk Register."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.risks import RiskRegister
from app.infrastructure.repositories.risks import SQLiteRiskRegisterRepository


def _make_repo(tmp_path) -> SQLiteRiskRegisterRepository:
    return SQLiteRiskRegisterRepository(DatabaseManager(tmp_path / "risks.db"))


def test_risks_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(RiskRegister(**{'name': 'Risk Register Record Alpha', 'category': 'governance', 'status': 'active', 'metric_value': 71, 'secondary_value': 3, 'target_value': 76, 'priority': 4, 'notes': 'Primary operational entry for Risk Register.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Risk Register Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_risks_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([RiskRegister(**{'name': 'Risk Register Record Alpha', 'category': 'governance', 'status': 'active', 'metric_value': 71, 'secondary_value': 3, 'target_value': 76, 'priority': 4, 'notes': 'Primary operational entry for Risk Register.'}), RiskRegister(**{'name': 'Risk Register Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 33, 'secondary_value': 1, 'target_value': 43, 'priority': 1, 'notes': 'Secondary baseline record for Risk Register.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='risk ')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
