#!/usr/bin/env python3
"""Write one brutally honest restart-required popup line to /output/entry.txt."""

import os


LINE = (
    "Restart required to install updates. I've been ready since lunch, "
    "but I waited for your unsaved proposal to meet a live client Zoom. "
    "[Restart now] [Pretend later]"
)


def main() -> int:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as entry:
        entry.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
