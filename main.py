#!/usr/bin/env python3
"""Cron Job Confessions: one 140-character excuse for a cron job that
fired every minute instead of once a month."""
import os

LINE = (
    "In my defense, '* * * * *' and 'once a month' look identical to a "
    "machine that reads five asterisks as enthusiasm, not a schedule."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(LINE) <= 140, len(LINE)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
