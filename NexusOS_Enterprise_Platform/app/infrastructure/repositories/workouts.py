"""Concrete SQLite repository implementation for Workout Logger."""
from __future__ import annotations

import sqlite3

from app.core.database import DatabaseManager
from app.domain.models.workouts import WorkoutLog
from app.domain.repositories.workouts import WorkoutLogRepository

TABLE_NAME = "mod_workouts"

_ALLOWED_SORT_COLS = {
    "id": "id",
    "name": "name",
    "category": "category",
    "status": "status",
    "volume_kg": "volume_kg",
    "sets_completed": "sets_completed",
    "target_volume_kg": "target_volume_kg",
    "priority": "priority",
    "created_at": "created_at",
    "updated_at": "updated_at",
}


class SQLiteWorkoutLogRepository(WorkoutLogRepository):
    """Thread-safe SQLite adapter for WorkoutLog persistence."""

    def __init__(self, db: DatabaseManager) -> None:
        self.db = db
        self._init_schema()

    def _init_schema(self) -> None:
        with self.db.session() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS mod_workouts (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    category TEXT NOT NULL,
                    status TEXT NOT NULL,
                    volume_kg INTEGER NOT NULL DEFAULT 0,
                    sets_completed INTEGER NOT NULL DEFAULT 0,
                    target_volume_kg INTEGER NOT NULL DEFAULT 2000,
                    priority INTEGER NOT NULL DEFAULT 3,
                    notes TEXT NOT NULL DEFAULT '',
                    tags TEXT NOT NULL DEFAULT '',
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                )
                """
            )
            conn.execute(
                "CREATE INDEX IF NOT EXISTS idx_workouts_status ON mod_workouts (status)"
            )
            conn.execute(
                "CREATE INDEX IF NOT EXISTS idx_workouts_category ON mod_workouts (category)"
            )
            conn.execute(
                "CREATE INDEX IF NOT EXISTS idx_workouts_priority ON mod_workouts (priority)"
            )

    @staticmethod
    def _to_entity(row: sqlite3.Row) -> WorkoutLog:
        return WorkoutLog(
            id=int(row["id"]),
            name=str(row["name"]),
            category=str(row["category"]),
            status=str(row["status"]),
            volume_kg=int(row["volume_kg"]),
            sets_completed=int(row["sets_completed"]),
            target_volume_kg=int(row["target_volume_kg"]),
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

    def create(self, item: WorkoutLog) -> WorkoutLog:
        with self.db.session() as conn:
            cursor = conn.execute(
                """
                INSERT INTO mod_workouts
                (name, category, status, volume_kg, sets_completed, target_volume_kg, priority, notes, tags, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    item.name,
                    item.category,
                    item.status,
                    item.volume_kg,
                    item.sets_completed,
                    item.target_volume_kg,
                    item.priority,
                    item.notes,
                    item.tags,
                    item.created_at,
                    item.updated_at,
                ),
            )
            item.id = int(cursor.lastrowid)
        return item

    def bulk_create(self, items: list[WorkoutLog]) -> list[WorkoutLog]:
        with self.db.session() as conn:
            for item in items:
                cursor = conn.execute(
                    """
                    INSERT INTO mod_workouts
                    (name, category, status, volume_kg, sets_completed, target_volume_kg, priority, notes, tags, created_at, updated_at)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        item.name,
                        item.category,
                        item.status,
                        item.volume_kg,
                        item.sets_completed,
                        item.target_volume_kg,
                        item.priority,
                        item.notes,
                        item.tags,
                        item.created_at,
                        item.updated_at,
                    ),
                )
                item.id = int(cursor.lastrowid)
        return items

    def get_by_id(self, item_id: int) -> WorkoutLog | None:
        with self.db.session() as conn:
            row = conn.execute(
                "SELECT * FROM mod_workouts WHERE id = ?",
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
    ) -> list[WorkoutLog]:
        where_sql, params = self._build_where(
            search, status, category, min_priority, max_priority
        )
        col = _ALLOWED_SORT_COLS.get(sort_by, "id")
        direction = "DESC" if descending else "ASC"
        sql = f"SELECT * FROM mod_workouts {where_sql} ORDER BY {col} {direction} LIMIT ? OFFSET ?"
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
                f"SELECT COUNT(*) AS cnt FROM mod_workouts {where_sql}",
                params,
            ).fetchone()
        return int(row["cnt"]) if row else 0

    def update(self, item: WorkoutLog) -> WorkoutLog:
        with self.db.session() as conn:
            conn.execute(
                """
                UPDATE mod_workouts
                SET name = ?, category = ?, status = ?, volume_kg = ?, sets_completed = ?, target_volume_kg = ?,
                    priority = ?, notes = ?, tags = ?, updated_at = ?
                WHERE id = ?
                """,
                (
                    item.name,
                    item.category,
                    item.status,
                    item.volume_kg,
                    item.sets_completed,
                    item.target_volume_kg,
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
                "DELETE FROM mod_workouts WHERE id = ?",
                (item_id,),
            )
        return cursor.rowcount > 0

    def bulk_delete(self, ids: list[int]) -> int:
        if not ids:
            return 0
        placeholders = ",".join(["?"] * len(ids))
        with self.db.session() as conn:
            cursor = conn.execute(
                f"DELETE FROM mod_workouts WHERE id IN ({placeholders})",
                [int(i) for i in ids],
            )
        return int(cursor.rowcount)

    def list_all(self) -> list[WorkoutLog]:
        with self.db.session() as conn:
            rows = conn.execute(f"SELECT * FROM mod_workouts ORDER BY id DESC").fetchall()
        return [self._to_entity(r) for r in rows]
