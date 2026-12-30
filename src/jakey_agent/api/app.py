"""Local API application."""

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, HTTPException, Response, status

from jakey_agent import __version__
from jakey_agent.config import get_settings
from jakey_agent.storage.store import Store
from jakey_agent.tasks.models import Task, TaskCreate, TaskStatus


def create_app(db_path: Path | None = None) -> FastAPI:
    @asynccontextmanager
    async def lifespan(application: FastAPI) -> AsyncIterator[None]:
        store = Store(db_path or Path(get_settings().db_path))
        await store.connect()
        application.state.store = store
        try:
            yield
        finally:
            await store.close()

    application = FastAPI(title="Jakey Agent", version=__version__, lifespan=lifespan)

    @application.get("/health")
    def health() -> dict[str, str]:
        return {"status": "ok", "version": __version__}

    @application.get("/ready")
    def ready() -> dict[str, str]:
        settings = get_settings()
        return {"status": "ready", "env": settings.env}

    @application.post("/tasks", status_code=status.HTTP_201_CREATED)
    async def create_task(payload: TaskCreate, response: Response) -> Task:
        store: Store = application.state.store
        task, created = await store.create_task(payload)
        if not created:
            response.status_code = status.HTTP_200_OK
        return task

    @application.get("/tasks/{task_id}")
    async def get_task(task_id: str) -> Task:
        store: Store = application.state.store
        try:
            return await store.task(task_id)
        except KeyError as exc:
            raise HTTPException(status_code=404, detail="task not found") from exc

    @application.post("/tasks/{task_id}/status")
    async def set_status(task_id: str, target: TaskStatus) -> Task:
        store: Store = application.state.store
        try:
            return await store.set_status(task_id, target)
        except KeyError as exc:
            raise HTTPException(status_code=404, detail="task not found") from exc
        except ValueError as exc:
            raise HTTPException(status_code=409, detail=str(exc)) from exc

    return application


app = create_app()
