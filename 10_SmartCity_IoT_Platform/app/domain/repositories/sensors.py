"""Abstract repository port for IoT Sensors."""
from __future__ import annotations

from abc import ABC, abstractmethod

from app.domain.models.sensors import IotSensor


class IotSensorRepository(ABC):
    """Persistence contract for IotSensor aggregates."""

    @abstractmethod
    def create(self, item: IotSensor) -> IotSensor:
        """Persist a new entity and assign its generated id."""

    @abstractmethod
    def bulk_create(self, items: list[IotSensor]) -> list[IotSensor]:
        """Persist multiple entities in a single transaction."""

    @abstractmethod
    def get_by_id(self, item_id: int) -> IotSensor | None:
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
    ) -> list[IotSensor]:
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
    def update(self, item: IotSensor) -> IotSensor:
        """Persist updates to an existing entity."""

    @abstractmethod
    def delete(self, item_id: int) -> bool:
        """Delete an entity by id and report whether a row was removed."""

    @abstractmethod
    def bulk_delete(self, ids: list[int]) -> int:
        """Delete multiple entities by id and return number deleted."""

    @abstractmethod
    def list_all(self) -> list[IotSensor]:
        """Return every entity in the table for analytics and export."""
