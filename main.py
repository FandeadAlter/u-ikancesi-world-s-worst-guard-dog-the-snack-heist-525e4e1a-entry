#!/usr/bin/env python3
"""World's Worst Guard Dog: The Snack Heist.

Writes one original wordless comedic image to /output/entry.png:
a dopey guard dog in an askew cap proudly holds a stool steady while a
tiny raccoon stands on it raiding the cookie jar on the kitchen counter.

The artwork ships in this repository as entry.png (1024x1024 PNG).
This program reads those bytes and writes a fresh file at the output
path (override with the OUTPUT_PATH environment variable or argv[1]
for local testing). Standard library only, no network.
"""

import os
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    asset = os.path.join(here, "entry.png")
    out = (
        sys.argv[1]
        if len(sys.argv) > 1
        else os.environ.get("OUTPUT_PATH", "/output/entry.png")
    )
    with open(asset, "rb") as fh:
        data = fh.read()
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise SystemExit("embedded asset is not a PNG")
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "wb") as fh:
        fh.write(data)
    print(f"wrote {out} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
