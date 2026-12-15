"""One original line about deploying code on a Friday."""

import os

LINE = "Deployed 4:58pm Friday. At 4:59, PagerDuty introduced me to all 14,000 users. Personally."


def main() -> None:
    assert 1 <= len(LINE) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
