"""Abstract repository port for API Key Audits."""
from __future__ import annotations

from abc import ABC, abstractmethod

from app.domain.models.api_keys import ApiKeyAudit


class ApiKeyAuditRepository(ABC):
    """Persistence contract for ApiKeyAudit aggregates."""

    @abstractmethod
    def create(self, item: ApiKeyAudit) -> ApiKeyAudit:
        """Persist a new entity and assign its generated id."""

    @abstractmethod
    def bulk_create(self, items: list[ApiKeyAudit]) -> list[ApiKeyAudit]:
        """Persist multiple entities in a single transaction."""

    @abstractmethod
    def get_by_id(self, item_id: int) -> ApiKeyAudit | None:
        """Retrieve one entity by primary key."""

    @abstractmethod
    def list_items(
        self,
        *,
        search: str | None = None,
        status: str | None = None,
        category: str | None = None,
        min_priority: int | None = None,
        max_priority: int | None = None,
        sort_by: str = "id",
        descending: bool = True,
        limit: int = 50,
        offset: int = 0,
    ) -> list[ApiKeyAudit]:
        """Query entities with filtering, sorting, and pagination."""

    @abstractmethod
    def count_items(
        self,
        *,
        search: str | None = None,
        status: str | None = None,
        category: str | None = None,
    ) -> int:
        """Count entities matching filter criteria."""

    @abstractmethod
    def update(self, item: ApiKeyAudit) -> ApiKeyAudit:
        """Persist updates to an existing entity."""

    @abstractmethod
    def delete(self, item_id: int) -> bool:
        """Delete an entity by id and report whether a row was removed."""

    @abstractmethod
    def bulk_delete(self, ids: list[int]) -> int:
        """Delete multiple entities by id and return number deleted."""

    @abstractmethod
    def list_all(self) -> list[ApiKeyAudit]:
        """Return every entity in the table for analytics and export."""
