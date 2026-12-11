#!/usr/bin/env python3
"""Write one brutally honest restart-required popup line to /output/entry.txt."""

import os
import tempfile


LINE = (
    "Restart required to install updates. I've been ready since lunch, "
    "but I waited for your unsaved proposal to meet a live client Zoom. "
    "[Restart now] [Pretend later]"
)

MAX_LINE_LENGTH = 199
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate_line(line: str) -> None:
    """Fail hard if the entry line breaks the one-line length contract."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line without newlines")
    if len(line) > MAX_LINE_LENGTH:
        raise ValueError(
            f"entry line is {len(line)} characters, "
            f"over the {MAX_LINE_LENGTH}-character limit"
        )


def write_atomically(path: str, content: str) -> None:
    """Write via a temp file in the same directory, then os.replace.

    Writing the temp file in the destination directory keeps the rename
    on the same filesystem, so readers only ever see the old complete
    file or the new complete file, never a partial write.
    """
    directory = os.path.dirname(path) or "."
    fd, tmp_path = tempfile.mkstemp(
        dir=directory, prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as tmp:
            tmp.write(content)
            tmp.flush()
            os.fsync(tmp.fileno())
        # mkstemp creates 0600; the entry must stay world-readable.
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, path)
    except BaseException:
        # Never leave a stray temp file behind on failure.
        try:
            os.unlink(tmp_path)
        except FileNotFoundError:
            pass
        raise


def main() -> int:
    validate_line(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    write_atomically(OUTPUT_PATH, LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
