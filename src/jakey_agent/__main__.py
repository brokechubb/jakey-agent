"""Run the local API."""

import uvicorn

from jakey_agent.config import get_settings


def main() -> None:
    """Start the local staging API."""

    settings = get_settings()
    uvicorn.run(
        "jakey_agent.api.app:app",
        host=settings.host,
        port=settings.port,
        log_level=settings.log_level.lower(),
        reload=False,
    )


if __name__ == "__main__":
    main()
