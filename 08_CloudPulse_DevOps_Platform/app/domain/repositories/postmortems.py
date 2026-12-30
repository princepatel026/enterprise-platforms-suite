"""Abstract repository port for Postmortems."""
from __future__ import annotations

from abc import ABC, abstractmethod

from app.domain.models.postmortems import PostmortemDoc


class PostmortemDocRepository(ABC):
    """Persistence contract for PostmortemDoc aggregates."""

    @abstractmethod
    def create(self, item: PostmortemDoc) -> PostmortemDoc:
        """Persist a new entity and assign its generated id."""

    @abstractmethod
    def bulk_create(self, items: list[PostmortemDoc]) -> list[PostmortemDoc]:
        """Persist multiple entities in a single transaction."""

    @abstractmethod
    def get_by_id(self, item_id: int) -> PostmortemDoc | None:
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
    ) -> list[PostmortemDoc]:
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
    def update(self, item: PostmortemDoc) -> PostmortemDoc:
        """Persist updates to an existing entity."""

    @abstractmethod
    def delete(self, item_id: int) -> bool:
        """Delete an entity by id and report whether a row was removed."""

    @abstractmethod
    def bulk_delete(self, ids: list[int]) -> int:
        """Delete multiple entities by id and return number deleted."""

    @abstractmethod
    def list_all(self) -> list[PostmortemDoc]:
        """Return every entity in the table for analytics and export."""
