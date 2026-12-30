"""SQLite store with forward-only migrations."""

from importlib.resources import files
from pathlib import Path
from uuid import uuid4

import aiosqlite

from jakey_agent.tasks.models import Task, TaskCreate, now_iso


class Store:
    """Small wrapper around SQLite for the task engine."""

    def __init__(self, path: Path) -> None:
        self.path = path
        self._db: aiosqlite.Connection | None = None

    async def connect(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self._db = await aiosqlite.connect(self.path)
        self._db.row_factory = aiosqlite.Row
        await self._db.execute("PRAGMA journal_mode = WAL")
        await self._db.execute("PRAGMA foreign_keys = ON")
        await self.migrate()

    async def migrate(self) -> None:
        db = self.require_db()
        await db.execute(
            "CREATE TABLE IF NOT EXISTS schema_migrations "
            "(name TEXT PRIMARY KEY, applied_at TEXT NOT NULL)"
        )
        applied = {
            row["name"]
            for row in await (await db.execute("SELECT name FROM schema_migrations")).fetchall()
        }
        root = files("jakey_agent.storage").joinpath("migrations")
        for migration in sorted(root.iterdir(), key=lambda item: item.name):
            if migration.name in applied or not migration.name.endswith(".sql"):
                continue
            await db.executescript(migration.read_text(encoding="utf-8"))
            await db.execute(
                "INSERT INTO schema_migrations (name, applied_at) VALUES (?, ?)",
                (migration.name, now_iso()),
            )
            await db.commit()

    async def close(self) -> None:
        if self._db is not None:
            await self._db.close()
            self._db = None

    def require_db(self) -> aiosqlite.Connection:
        if self._db is None:
            raise RuntimeError("store is not connected")
        return self._db

    async def create_task(self, payload: TaskCreate) -> tuple[Task, bool]:
        """Insert a task once. Returns (task, created)."""

        existing = await self.task_by_message(payload.message_id)
        if existing is not None:
            return existing, False

        task_id = f"task_{uuid4().hex}"
        stamp = now_iso()
        await self.require_db().execute(
            """
            INSERT INTO tasks (
                id, message_id, guild_id, channel_id, requester_id, source, objective,
                status, risk_tolerance, legal_risk, route, idempotency_key,
                created_at, updated_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, 'received', ?, 'none', 'official', ?, ?, ?)
            """,
            (
                task_id,
                payload.message_id,
                payload.guild_id,
                payload.channel_id,
                payload.requester_id,
                payload.source,
                payload.objective,
                payload.risk_tolerance,
                payload.idempotency_key,
                stamp,
                stamp,
            ),
        )
        await self.require_db().commit()
        await self.add_event(task_id, "created", {})
        created = await self.task(task_id)
        return created, True

    async def task(self, task_id: str) -> Task:
        row = await (
            await self.require_db().execute("SELECT * FROM tasks WHERE id = ?", (task_id,))
        ).fetchone()
        if row is None:
            raise KeyError(task_id)
        return Task(**dict(row))

    async def task_by_message(self, message_id: str) -> Task | None:
        row = await (
            await self.require_db().execute(
                "SELECT * FROM tasks WHERE message_id = ?", (message_id,)
            )
        ).fetchone()
        return Task(**dict(row)) if row is not None else None

    async def set_status(self, task_id: str, status: str) -> Task:
        task = await self.task(task_id)
        from jakey_agent.tasks.models import check_transition

        check_transition(task.status, status)  # type: ignore[arg-type]
        await self.require_db().execute(
            "UPDATE tasks SET status = ?, updated_at = ? WHERE id = ?",
            (status, now_iso(), task_id),
        )
        await self.require_db().commit()
        await self.add_event(task_id, "status", {"status": status})
        return await self.task(task_id)

    async def add_event(self, task_id: str, kind: str, payload: dict[str, object]) -> None:
        import json

        await self.require_db().execute(
            "INSERT INTO task_events (task_id, kind, payload, created_at) VALUES (?, ?, ?, ?)",
            (task_id, kind, json.dumps(payload), now_iso()),
        )
        await self.require_db().commit()
