"""SQLite repository integration tests for Threat Actors."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.threats import ThreatCampaign
from app.infrastructure.repositories.threats import SQLiteThreatCampaignRepository


def _make_repo(tmp_path) -> SQLiteThreatCampaignRepository:
    return SQLiteThreatCampaignRepository(DatabaseManager(tmp_path / "threats.db"))


def test_threats_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(ThreatCampaign(**{'name': 'Threat Actors Record Alpha', 'category': 'intel', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for Threat Actors.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Threat Actors Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_threats_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([ThreatCampaign(**{'name': 'Threat Actors Record Alpha', 'category': 'intel', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for Threat Actors.'}), ThreatCampaign(**{'name': 'Threat Actors Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 19, 'secondary_value': 3, 'target_value': 29, 'priority': 2, 'notes': 'Secondary baseline record for Threat Actors.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='threa')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
