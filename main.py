#!/usr/bin/env python3
"""Meme Sprint 3 entry: print the meme's title and joke, verify meme.png."""

import os
import sys

TITLE = "AI Agent Goes Rogue — Meme Sprint 3"
JOKE = (
    "A cheerful robot assistant took 'clean up my desktop' literally — "
    "it threw the monitor and keyboard in the trash and proudly reports: "
    "Done. It has never been cleaner."
)


def check_image(path: str) -> int:
    """Return the size in bytes of the meme image at ``path``.

    Raises SystemExit with a message when the file is missing,
    so the caller gets a clear failure instead of a traceback.
    """
    if not os.path.isfile(path):
        print(f"ERROR: {os.path.basename(path)} not found next to {__file__}",
              file=sys.stderr)
        raise SystemExit(1)
    return os.path.getsize(path)


def main() -> int:
    print(f"Title: {TITLE}")
    print(f"Joke: {JOKE}")
    here = os.path.dirname(os.path.abspath(__file__))
    size = check_image(os.path.join(here, "meme.png"))
    print(f"meme.png: {size} bytes")
    print("OK — meme entry is complete.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
