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


def asset_path() -> str:
    """Return the path of the artwork shipped beside this program."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def resolve_output_path(argv: list[str]) -> str:
    """Pick the destination: argv[1], else $OUTPUT_PATH, else the default."""
    if len(argv) > 1:
        return argv[1]
    return os.environ.get("OUTPUT_PATH", "/output/entry.png")


def load_asset(path: str) -> bytes:
    """Read the embedded artwork bytes from disk."""
    with open(path, "rb") as fh:
        return fh.read()


def write_output(out: str, data: bytes) -> None:
    """Write data to out, creating the parent directory if needed."""
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "wb") as fh:
        fh.write(data)


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_SIZE = (1024, 1024)


def validate_png(data: bytes) -> None:
    """Fail loudly unless data is a PNG of the expected dimensions.

    The width and height live in the IHDR chunk, which always follows
    the 8-byte signature: length (4) + "IHDR" (4), then width and
    height as big-endian 32-bit integers at offsets 16 and 20.
    """
    if len(data) < 24 or not data.startswith(PNG_SIGNATURE):
        raise SystemExit("embedded asset is not a PNG")
    if data[12:16] != b"IHDR":
        raise SystemExit("embedded PNG is missing its IHDR chunk")
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if (width, height) != EXPECTED_SIZE:
        raise SystemExit(
            f"embedded PNG is {width}x{height}, expected "
            f"{EXPECTED_SIZE[0]}x{EXPECTED_SIZE[1]}"
        )


def main() -> int:
    out = resolve_output_path(sys.argv)
    data = load_asset(asset_path())
    validate_png(data)
    write_output(out, data)
    print(f"wrote {out} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
