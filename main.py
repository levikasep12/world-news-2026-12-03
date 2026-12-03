#!/usr/bin/env python3
"""Copy the finished 3 December 2026 news image to the output.

The image was drawn beforehand by draw.py (Pillow, local
render only); this entrypoint is standard-library only and
deterministic: it copies the same bytes on every run. It
resolves paths from this file's own directory, never from
the process working directory.
"""

import os
from pathlib import Path

HERE = Path(__file__).resolve().parent


def output_dir() -> Path:
    """The harness mounts /output; MAKEFUN_OUTPUT_DIR overrides it.

    Locally, where neither exists, write beside this script so
    the program can still be run and verified by hand.
    """
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    harness = Path("/output")
    if harness.is_dir() and os.access(harness, os.W_OK):
        return harness
    return HERE / "output"


def main() -> None:
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    src = HERE / "entry.png"
    data = src.read_bytes()
    # Gate checks: a whole PNG of at most 1 MiB.
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise SystemExit("entry.png is not a PNG")
    if len(data) > 1048576:
        raise SystemExit(f"entry.png is {len(data)} bytes, cap is 1048576")
    dst = out / "entry.png"
    dst.write_bytes(data)
    if dst.read_bytes() != data:
        raise SystemExit("short copy")
    print(f"copied {len(data)} bytes -> {dst}")


if __name__ == "__main__":
    main()
