"""Concrete SQLite repository implementation for Purchase Orders."""
from __future__ import annotations

import sqlite3

from app.core.database import DatabaseManager
from app.domain.models.purchase_orders import PurchaseOrder
from app.domain.repositories.purchase_orders import PurchaseOrderRepository

TABLE_NAME = "mod_purchase_orders"

_ALLOWED_SORT_COLS = {
    "id": "id",
    "name": "name",
    "category": "category",
    "status": "status",
    "metric_value": "metric_value",
    "secondary_value": "secondary_value",
    "target_value": "target_value",
    "priority": "priority",
    "created_at": "created_at",
    "updated_at": "updated_at",
}


class SQLitePurchaseOrderRepository(PurchaseOrderRepository):
    """Thread-safe SQLite adapter for PurchaseOrder persistence."""

    def __init__(self, db: DatabaseManager) -> None:
        self.db = db
        self._init_schema()

    def _init_schema(self) -> None:
        with self.db.session() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS mod_purchase_orders (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    category TEXT NOT NULL,
                    status TEXT NOT NULL,
                    metric_value INTEGER NOT NULL DEFAULT 0,
                    secondary_value INTEGER NOT NULL DEFAULT 0,
                    target_value INTEGER NOT NULL DEFAULT 54,
                    priority INTEGER NOT NULL DEFAULT 3,
                    notes TEXT NOT NULL DEFAULT '',
                    tags TEXT NOT NULL DEFAULT '',
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                )
                """
            )
            conn.execute(
                "CREATE INDEX IF NOT EXISTS idx_purchase_orders_status ON mod_purchase_orders (status)"
            )
            conn.execute(
                "CREATE INDEX IF NOT EXISTS idx_purchase_orders_category ON mod_purchase_orders (category)"
            )
            conn.execute(
                "CREATE INDEX IF NOT EXISTS idx_purchase_orders_priority ON mod_purchase_orders (priority)"
            )

    @staticmethod
    def _to_entity(row: sqlite3.Row) -> PurchaseOrder:
        return PurchaseOrder(
            id=int(row["id"]),
            name=str(row["name"]),
            category=str(row["category"]),
            status=str(row["status"]),
            metric_value=int(row["metric_value"]),
            secondary_value=int(row["secondary_value"]),
            target_value=int(row["target_value"]),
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

    def create(self, item: PurchaseOrder) -> PurchaseOrder:
        with self.db.session() as conn:
            cursor = conn.execute(
                """
                INSERT INTO mod_purchase_orders
                (name, category, status, metric_value, secondary_value, target_value, priority, notes, tags, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    item.name,
                    item.category,
                    item.status,
                    item.metric_value,
                    item.secondary_value,
                    item.target_value,
                    item.priority,
                    item.notes,
                    item.tags,
                    item.created_at,
                    item.updated_at,
                ),
            )
            item.id = int(cursor.lastrowid)
        return item

    def bulk_create(self, items: list[PurchaseOrder]) -> list[PurchaseOrder]:
        with self.db.session() as conn:
            for item in items:
                cursor = conn.execute(
                    """
                    INSERT INTO mod_purchase_orders
                    (name, category, status, metric_value, secondary_value, target_value, priority, notes, tags, created_at, updated_at)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        item.name,
                        item.category,
                        item.status,
                        item.metric_value,
                        item.secondary_value,
                        item.target_value,
                        item.priority,
                        item.notes,
                        item.tags,
                        item.created_at,
                        item.updated_at,
                    ),
                )
                item.id = int(cursor.lastrowid)
        return items

    def get_by_id(self, item_id: int) -> PurchaseOrder | None:
        with self.db.session() as conn:
            row = conn.execute(
                "SELECT * FROM mod_purchase_orders WHERE id = ?",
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
    ) -> list[PurchaseOrder]:
        where_sql, params = self._build_where(
            search, status, category, min_priority, max_priority
        )
        col = _ALLOWED_SORT_COLS.get(sort_by, "id")
        direction = "DESC" if descending else "ASC"
        sql = f"SELECT * FROM mod_purchase_orders {where_sql} ORDER BY {col} {direction} LIMIT ? OFFSET ?"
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
                f"SELECT COUNT(*) AS cnt FROM mod_purchase_orders {where_sql}",
                params,
            ).fetchone()
        return int(row["cnt"]) if row else 0

    def update(self, item: PurchaseOrder) -> PurchaseOrder:
        with self.db.session() as conn:
            conn.execute(
                """
                UPDATE mod_purchase_orders
                SET name = ?, category = ?, status = ?, metric_value = ?, secondary_value = ?, target_value = ?,
                    priority = ?, notes = ?, tags = ?, updated_at = ?
                WHERE id = ?
                """,
                (
                    item.name,
                    item.category,
                    item.status,
                    item.metric_value,
                    item.secondary_value,
                    item.target_value,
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
                "DELETE FROM mod_purchase_orders WHERE id = ?",
                (item_id,),
            )
        return cursor.rowcount > 0

    def bulk_delete(self, ids: list[int]) -> int:
        if not ids:
            return 0
        placeholders = ",".join(["?"] * len(ids))
        with self.db.session() as conn:
            cursor = conn.execute(
                f"DELETE FROM mod_purchase_orders WHERE id IN ({placeholders})",
                [int(i) for i in ids],
            )
        return int(cursor.rowcount)

    def list_all(self) -> list[PurchaseOrder]:
        with self.db.session() as conn:
            rows = conn.execute(f"SELECT * FROM mod_purchase_orders ORDER BY id DESC").fetchall()
        return [self._to_entity(r) for r in rows]
