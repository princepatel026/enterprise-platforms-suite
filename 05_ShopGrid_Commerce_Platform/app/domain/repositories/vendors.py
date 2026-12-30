"""Abstract repository port for Vendors."""
from __future__ import annotations

from abc import ABC, abstractmethod

from app.domain.models.vendors import VendorAccount


class VendorAccountRepository(ABC):
    """Persistence contract for VendorAccount aggregates."""

    @abstractmethod
    def create(self, item: VendorAccount) -> VendorAccount:
        """Persist a new entity and assign its generated id."""

    @abstractmethod
    def bulk_create(self, items: list[VendorAccount]) -> list[VendorAccount]:
        """Persist multiple entities in a single transaction."""

    @abstractmethod
    def get_by_id(self, item_id: int) -> VendorAccount | None:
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
    ) -> list[VendorAccount]:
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
    def update(self, item: VendorAccount) -> VendorAccount:
        """Persist updates to an existing entity."""

    @abstractmethod
    def delete(self, item_id: int) -> bool:
        """Delete an entity by id and report whether a row was removed."""

    @abstractmethod
    def bulk_delete(self, ids: list[int]) -> int:
        """Delete multiple entities by id and return number deleted."""

    @abstractmethod
    def list_all(self) -> list[VendorAccount]:
        """Return every entity in the table for analytics and export."""
