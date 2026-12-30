"""MCP process placeholder."""

import time


def main() -> None:
    """Keep the MCP process alive until tool servers land."""

    while True:
        time.sleep(3600)


if __name__ == "__main__":
    main()
