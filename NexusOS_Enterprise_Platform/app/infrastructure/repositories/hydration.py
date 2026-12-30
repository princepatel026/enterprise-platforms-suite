"""Concrete SQLite repository implementation for Hydration Tracker."""
from __future__ import annotations

import sqlite3

from app.core.database import DatabaseManager
from app.domain.models.hydration import HydrationLog
from app.domain.repositories.hydration import HydrationLogRepository

TABLE_NAME = "mod_hydration"

_ALLOWED_SORT_COLS = {
    "id": "id",
    "name": "name",
    "category": "category",
    "status": "status",
    "amount_ml": "amount_ml",
    "electrolyte_score": "electrolyte_score",
    "daily_goal_ml": "daily_goal_ml",
    "priority": "priority",
    "created_at": "created_at",
    "updated_at": "updated_at",
}


class SQLiteHydrationLogRepository(HydrationLogRepository):
    """Thread-safe SQLite adapter for HydrationLog persistence."""

    def __init__(self, db: DatabaseManager) -> None:
        self.db = db
        self._init_schema()

    def _init_schema(self) -> None:
        with self.db.session() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS mod_hydration (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    category TEXT NOT NULL,
                    status TEXT NOT NULL,
                    amount_ml INTEGER NOT NULL DEFAULT 0,
                    electrolyte_score INTEGER NOT NULL DEFAULT 0,
                    daily_goal_ml INTEGER NOT NULL DEFAULT 2500,
                    priority INTEGER NOT NULL DEFAULT 3,
                    notes TEXT NOT NULL DEFAULT '',
                    tags TEXT NOT NULL DEFAULT '',
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                )
                """
            )
            conn.execute(
                "CREATE INDEX IF NOT EXISTS idx_hydration_status ON mod_hydration (status)"
            )
            conn.execute(
                "CREATE INDEX IF NOT EXISTS idx_hydration_category ON mod_hydration (category)"
            )
            conn.execute(
                "CREATE INDEX IF NOT EXISTS idx_hydration_priority ON mod_hydration (priority)"
            )

    @staticmethod
    def _to_entity(row: sqlite3.Row) -> HydrationLog:
        return HydrationLog(
            id=int(row["id"]),
            name=str(row["name"]),
            category=str(row["category"]),
            status=str(row["status"]),
            amount_ml=int(row["amount_ml"]),
            electrolyte_score=int(row["electrolyte_score"]),
            daily_goal_ml=int(row["daily_goal_ml"]),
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

    def create(self, item: HydrationLog) -> HydrationLog:
        with self.db.session() as conn:
            cursor = conn.execute(
                """
                INSERT INTO mod_hydration
                (name, category, status, amount_ml, electrolyte_score, daily_goal_ml, priority, notes, tags, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    item.name,
                    item.category,
                    item.status,
                    item.amount_ml,
                    item.electrolyte_score,
                    item.daily_goal_ml,
                    item.priority,
                    item.notes,
                    item.tags,
                    item.created_at,
                    item.updated_at,
                ),
            )
            item.id = int(cursor.lastrowid)
        return item

    def bulk_create(self, items: list[HydrationLog]) -> list[HydrationLog]:
        with self.db.session() as conn:
            for item in items:
                cursor = conn.execute(
                    """
                    INSERT INTO mod_hydration
                    (name, category, status, amount_ml, electrolyte_score, daily_goal_ml, priority, notes, tags, created_at, updated_at)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        item.name,
                        item.category,
                        item.status,
                        item.amount_ml,
                        item.electrolyte_score,
                        item.daily_goal_ml,
                        item.priority,
                        item.notes,
                        item.tags,
                        item.created_at,
                        item.updated_at,
                    ),
                )
                item.id = int(cursor.lastrowid)
        return items

    def get_by_id(self, item_id: int) -> HydrationLog | None:
        with self.db.session() as conn:
            row = conn.execute(
                "SELECT * FROM mod_hydration WHERE id = ?",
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
    ) -> list[HydrationLog]:
        where_sql, params = self._build_where(
            search, status, category, min_priority, max_priority
        )
        col = _ALLOWED_SORT_COLS.get(sort_by, "id")
        direction = "DESC" if descending else "ASC"
        sql = f"SELECT * FROM mod_hydration {where_sql} ORDER BY {col} {direction} LIMIT ? OFFSET ?"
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
                f"SELECT COUNT(*) AS cnt FROM mod_hydration {where_sql}",
                params,
            ).fetchone()
        return int(row["cnt"]) if row else 0

    def update(self, item: HydrationLog) -> HydrationLog:
        with self.db.session() as conn:
            conn.execute(
                """
                UPDATE mod_hydration
                SET name = ?, category = ?, status = ?, amount_ml = ?, electrolyte_score = ?, daily_goal_ml = ?,
                    priority = ?, notes = ?, tags = ?, updated_at = ?
                WHERE id = ?
                """,
                (
                    item.name,
                    item.category,
                    item.status,
                    item.amount_ml,
                    item.electrolyte_score,
                    item.daily_goal_ml,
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
                "DELETE FROM mod_hydration WHERE id = ?",
                (item_id,),
            )
        return cursor.rowcount > 0

    def bulk_delete(self, ids: list[int]) -> int:
        if not ids:
            return 0
        placeholders = ",".join(["?"] * len(ids))
        with self.db.session() as conn:
            cursor = conn.execute(
                f"DELETE FROM mod_hydration WHERE id IN ({placeholders})",
                [int(i) for i in ids],
            )
        return int(cursor.rowcount)

    def list_all(self) -> list[HydrationLog]:
        with self.db.session() as conn:
            rows = conn.execute(f"SELECT * FROM mod_hydration ORDER BY id DESC").fetchall()
        return [self._to_entity(r) for r in rows]
