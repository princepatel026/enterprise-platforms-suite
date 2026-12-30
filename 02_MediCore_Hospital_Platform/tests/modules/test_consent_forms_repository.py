"""SQLite repository integration tests for Consent Forms."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.consent_forms import ConsentForm
from app.infrastructure.repositories.consent_forms import SQLiteConsentFormRepository


def _make_repo(tmp_path) -> SQLiteConsentFormRepository:
    return SQLiteConsentFormRepository(DatabaseManager(tmp_path / "consent_forms.db"))


def test_consent_forms_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(ConsentForm(**{'name': 'Consent Forms Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 87, 'secondary_value': 4, 'target_value': 92, 'priority': 2, 'notes': 'Primary operational entry for Consent Forms.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Consent Forms Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_consent_forms_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([ConsentForm(**{'name': 'Consent Forms Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 87, 'secondary_value': 4, 'target_value': 92, 'priority': 2, 'notes': 'Primary operational entry for Consent Forms.'}), ConsentForm(**{'name': 'Consent Forms Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 41, 'secondary_value': 1, 'target_value': 51, 'priority': 4, 'notes': 'Secondary baseline record for Consent Forms.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='conse')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
