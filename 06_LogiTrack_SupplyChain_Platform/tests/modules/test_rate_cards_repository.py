"""SQLite repository integration tests for Rate Cards."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.rate_cards import RateCard
from app.infrastructure.repositories.rate_cards import SQLiteRateCardRepository


def _make_repo(tmp_path) -> SQLiteRateCardRepository:
    return SQLiteRateCardRepository(DatabaseManager(tmp_path / "rate_cards.db"))


def test_rate_cards_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(RateCard(**{'name': 'Rate Cards Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 77, 'secondary_value': 6, 'target_value': 82, 'priority': 2, 'notes': 'Primary operational entry for Rate Cards.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Rate Cards Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_rate_cards_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([RateCard(**{'name': 'Rate Cards Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 77, 'secondary_value': 6, 'target_value': 82, 'priority': 2, 'notes': 'Primary operational entry for Rate Cards.'}), RateCard(**{'name': 'Rate Cards Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 36, 'secondary_value': 4, 'target_value': 46, 'priority': 4, 'notes': 'Secondary baseline record for Rate Cards.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='rate ')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
