"""Scheduler process placeholder."""

import time


def main() -> None:
    """Keep the scheduler process alive until durable timers land."""

    while True:
        time.sleep(3600)


if __name__ == "__main__":
    main()
