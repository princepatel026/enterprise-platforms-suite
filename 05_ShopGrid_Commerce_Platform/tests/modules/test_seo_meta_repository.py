"""SQLite repository integration tests for SEO Pages."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.seo_meta import SeoMetadata
from app.infrastructure.repositories.seo_meta import SQLiteSeoMetadataRepository


def _make_repo(tmp_path) -> SQLiteSeoMetadataRepository:
    return SQLiteSeoMetadataRepository(DatabaseManager(tmp_path / "seo_meta.db"))


def test_seo_meta_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(SeoMetadata(**{'name': 'SEO Pages Record Alpha', 'category': 'marketing', 'status': 'active', 'metric_value': 83, 'secondary_value': 9, 'target_value': 88, 'priority': 5, 'notes': 'Primary operational entry for SEO Pages.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'SEO Pages Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_seo_meta_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([SeoMetadata(**{'name': 'SEO Pages Record Alpha', 'category': 'marketing', 'status': 'active', 'metric_value': 83, 'secondary_value': 9, 'target_value': 88, 'priority': 5, 'notes': 'Primary operational entry for SEO Pages.'}), SeoMetadata(**{'name': 'SEO Pages Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 39, 'secondary_value': 3, 'target_value': 49, 'priority': 2, 'notes': 'Secondary baseline record for SEO Pages.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='seo p')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
