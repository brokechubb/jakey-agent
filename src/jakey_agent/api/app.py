"""Local API application."""

from fastapi import FastAPI

from jakey_agent import __version__
from jakey_agent.config import get_settings

app = FastAPI(title="Jakey Agent", version=__version__)


@app.get("/health")
def health() -> dict[str, str]:
    """Liveness probe."""

    return {"status": "ok", "version": __version__}


@app.get("/ready")
def ready() -> dict[str, str]:
    """Readiness probe.

    Dependencies are added as their services land. The API is ready when its
    own configuration loaded.
    """

    settings = get_settings()
    return {"status": "ready", "env": settings.env}
