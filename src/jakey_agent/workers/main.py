"""Worker process placeholder."""

import time


def main() -> None:
    """Keep the worker process alive until the task loop lands."""

    while True:
        time.sleep(3600)


if __name__ == "__main__":
    main()
