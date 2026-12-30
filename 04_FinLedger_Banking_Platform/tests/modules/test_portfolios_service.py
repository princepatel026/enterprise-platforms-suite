"""Application service tests for Portfolios."""
from __future__ import annotations

import pytest

from app.application.schemas.portfolios import (
    AssetPortfolioBulkCreate,
    AssetPortfolioCreate,
    AssetPortfolioUpdate,
)
from app.application.services.portfolios import AssetPortfolioService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.portfolios import SQLiteAssetPortfolioRepository


def _make_service(tmp_path) -> tuple[AssetPortfolioService, EventBus]:
    repo = SQLiteAssetPortfolioRepository(DatabaseManager(tmp_path / "portfolios_svc.db"))
    bus = EventBus()
    return AssetPortfolioService(repo=repo, event_bus=bus), bus


def test_portfolios_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(AssetPortfolioCreate(**{'name': 'Portfolios Record Alpha', 'category': 'wealth', 'status': 'active', 'metric_value': 59, 'secondary_value': 4, 'target_value': 64, 'priority': 3, 'notes': 'Primary operational entry for Portfolios.'}))
    assert created.id is not None
    updated = svc.update(created.id, AssetPortfolioUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_portfolios_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(AssetPortfolioCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        AssetPortfolioBulkCreate(items=[AssetPortfolioCreate(**{'name': 'Portfolios Record Alpha', 'category': 'wealth', 'status': 'active', 'metric_value': 59, 'secondary_value': 4, 'target_value': 64, 'priority': 3, 'notes': 'Primary operational entry for Portfolios.'}), AssetPortfolioCreate(**{'name': 'Portfolios Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 27, 'secondary_value': 3, 'target_value': 37, 'priority': 5, 'notes': 'Secondary baseline record for Portfolios.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
