PRAGMA journal_mode = WAL;
PRAGMA foreign_keys = ON;

CREATE TABLE tasks (
    id TEXT PRIMARY KEY,
    message_id TEXT NOT NULL UNIQUE,
    guild_id TEXT,
    channel_id TEXT NOT NULL,
    requester_id TEXT NOT NULL,
    objective TEXT NOT NULL,
    status TEXT NOT NULL,
    risk_tolerance TEXT NOT NULL DEFAULT 'degen',
    legal_risk TEXT NOT NULL DEFAULT 'none',
    route TEXT NOT NULL DEFAULT 'official',
    idempotency_key TEXT NOT NULL UNIQUE,
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL
);

CREATE INDEX tasks_status_created ON tasks (status, created_at);
CREATE INDEX tasks_guild_created ON tasks (guild_id, created_at);

CREATE TABLE task_steps (
    id TEXT PRIMARY KEY,
    task_id TEXT NOT NULL REFERENCES tasks (id) ON DELETE CASCADE,
    ordinal INTEGER NOT NULL,
    title TEXT NOT NULL,
    status TEXT NOT NULL,
    output TEXT,
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL,
    UNIQUE (task_id, ordinal)
);

CREATE TABLE task_events (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    task_id TEXT NOT NULL REFERENCES tasks (id) ON DELETE CASCADE,
    kind TEXT NOT NULL,
    payload TEXT NOT NULL,
    created_at TEXT NOT NULL
);

CREATE INDEX task_events_task_time ON task_events (task_id, created_at);
