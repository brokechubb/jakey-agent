"""Gateway process placeholder."""

import time


def main() -> None:
    """Keep the gateway process alive until Discord startup lands."""

    while True:
        time.sleep(3600)


if __name__ == "__main__":
    main()
