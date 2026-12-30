"""Concrete SQLite repository implementation for Inventory Registry."""
from __future__ import annotations

import sqlite3

from app.core.database import DatabaseManager
from app.domain.models.inventory import InventoryItem
from app.domain.repositories.inventory import InventoryItemRepository

TABLE_NAME = "mod_inventory"

_ALLOWED_SORT_COLS = {
    "id": "id",
    "name": "name",
    "category": "category",
    "status": "status",
    "quantity": "quantity",
    "unit_cost_cents": "unit_cost_cents",
    "reorder_level": "reorder_level",
    "priority": "priority",
    "created_at": "created_at",
    "updated_at": "updated_at",
}


class SQLiteInventoryItemRepository(InventoryItemRepository):
    """Thread-safe SQLite adapter for InventoryItem persistence."""

    def __init__(self, db: DatabaseManager) -> None:
        self.db = db
        self._init_schema()

    def _init_schema(self) -> None:
        with self.db.session() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS mod_inventory (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    category TEXT NOT NULL,
                    status TEXT NOT NULL,
                    quantity INTEGER NOT NULL DEFAULT 0,
                    unit_cost_cents INTEGER NOT NULL DEFAULT 0,
                    reorder_level INTEGER NOT NULL DEFAULT 10,
                    priority INTEGER NOT NULL DEFAULT 3,
                    notes TEXT NOT NULL DEFAULT '',
                    tags TEXT NOT NULL DEFAULT '',
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                )
                """
            )
            conn.execute(
                "CREATE INDEX IF NOT EXISTS idx_inventory_status ON mod_inventory (status)"
            )
            conn.execute(
                "CREATE INDEX IF NOT EXISTS idx_inventory_category ON mod_inventory (category)"
            )
            conn.execute(
                "CREATE INDEX IF NOT EXISTS idx_inventory_priority ON mod_inventory (priority)"
            )

    @staticmethod
    def _to_entity(row: sqlite3.Row) -> InventoryItem:
        return InventoryItem(
            id=int(row["id"]),
            name=str(row["name"]),
            category=str(row["category"]),
            status=str(row["status"]),
            quantity=int(row["quantity"]),
            unit_cost_cents=int(row["unit_cost_cents"]),
            reorder_level=int(row["reorder_level"]),
            priority=int(row["priority"]),
            notes=str(row["notes"]),
            tags=str(row["tags"]),
            created_at=str(row["created_at"]),
            updated_at=str(row["updated_at"]),
        )

    @staticmethod
    def _build_where(
        search: str | None,
        status: str | None,
        category: str | None,
        min_priority: int | None = None,
        max_priority: int | None = None,
    ) -> tuple[str, list]:
        clauses: list[str] = []
        params: list = []
        if search and search.strip():
            like = f"%{search.strip().lower()}%"
            clauses.append("(LOWER(name) LIKE ? OR LOWER(notes) LIKE ? OR LOWER(tags) LIKE ?)")
            params.extend([like, like, like])
        if status and status.strip():
            clauses.append("LOWER(status) = ?")
            params.append(status.strip().lower())
        if category and category.strip():
            clauses.append("LOWER(category) = ?")
            params.append(category.strip().lower())
        if min_priority is not None:
            clauses.append("priority >= ?")
            params.append(int(min_priority))
        if max_priority is not None:
            clauses.append("priority <= ?")
            params.append(int(max_priority))
        where_sql = f"WHERE {' AND '.join(clauses)}" if clauses else ""
        return where_sql, params

    def create(self, item: InventoryItem) -> InventoryItem:
        with self.db.session() as conn:
            cursor = conn.execute(
                """
                INSERT INTO mod_inventory
                (name, category, status, quantity, unit_cost_cents, reorder_level, priority, notes, tags, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    item.name,
                    item.category,
                    item.status,
                    item.quantity,
                    item.unit_cost_cents,
                    item.reorder_level,
                    item.priority,
                    item.notes,
                    item.tags,
                    item.created_at,
                    item.updated_at,
                ),
            )
            item.id = int(cursor.lastrowid)
        return item

    def bulk_create(self, items: list[InventoryItem]) -> list[InventoryItem]:
        with self.db.session() as conn:
            for item in items:
                cursor = conn.execute(
                    """
                    INSERT INTO mod_inventory
                    (name, category, status, quantity, unit_cost_cents, reorder_level, priority, notes, tags, created_at, updated_at)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        item.name,
                        item.category,
                        item.status,
                        item.quantity,
                        item.unit_cost_cents,
                        item.reorder_level,
                        item.priority,
                        item.notes,
                        item.tags,
                        item.created_at,
                        item.updated_at,
                    ),
                )
                item.id = int(cursor.lastrowid)
        return items

    def get_by_id(self, item_id: int) -> InventoryItem | None:
        with self.db.session() as conn:
            row = conn.execute(
                "SELECT * FROM mod_inventory WHERE id = ?",
                (item_id,),
            ).fetchone()
        return self._to_entity(row) if row else None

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
    ) -> list[InventoryItem]:
        where_sql, params = self._build_where(
            search, status, category, min_priority, max_priority
        )
        col = _ALLOWED_SORT_COLS.get(sort_by, "id")
        direction = "DESC" if descending else "ASC"
        sql = f"SELECT * FROM mod_inventory {where_sql} ORDER BY {col} {direction} LIMIT ? OFFSET ?"
        params.extend([int(limit), int(offset)])
        with self.db.session() as conn:
            rows = conn.execute(sql, params).fetchall()
        return [self._to_entity(r) for r in rows]

    def count_items(
        self,
        *,
        search: str | None = None,
        status: str | None = None,
        category: str | None = None,
    ) -> int:
        where_sql, params = self._build_where(search, status, category)
        with self.db.session() as conn:
            row = conn.execute(
                f"SELECT COUNT(*) AS cnt FROM mod_inventory {where_sql}",
                params,
            ).fetchone()
        return int(row["cnt"]) if row else 0

    def update(self, item: InventoryItem) -> InventoryItem:
        with self.db.session() as conn:
            conn.execute(
                """
                UPDATE mod_inventory
                SET name = ?, category = ?, status = ?, quantity = ?, unit_cost_cents = ?, reorder_level = ?,
                    priority = ?, notes = ?, tags = ?, updated_at = ?
                WHERE id = ?
                """,
                (
                    item.name,
                    item.category,
                    item.status,
                    item.quantity,
                    item.unit_cost_cents,
                    item.reorder_level,
                    item.priority,
                    item.notes,
                    item.tags,
                    item.updated_at,
                    item.id,
                ),
            )
        return item

    def delete(self, item_id: int) -> bool:
        with self.db.session() as conn:
            cursor = conn.execute(
                "DELETE FROM mod_inventory WHERE id = ?",
                (item_id,),
            )
        return cursor.rowcount > 0

    def bulk_delete(self, ids: list[int]) -> int:
        if not ids:
            return 0
        placeholders = ",".join(["?"] * len(ids))
        with self.db.session() as conn:
            cursor = conn.execute(
                f"DELETE FROM mod_inventory WHERE id IN ({placeholders})",
                [int(i) for i in ids],
            )
        return int(cursor.rowcount)

    def list_all(self) -> list[InventoryItem]:
        with self.db.session() as conn:
            rows = conn.execute(f"SELECT * FROM mod_inventory ORDER BY id DESC").fetchall()
        return [self._to_entity(r) for r in rows]
