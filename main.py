#!/usr/bin/env python3
"""Sleepy Owl Barista — copy the artwork to /output/entry.png.

Deterministic, standard-library only, no network access. The artwork is a
1024x1024 PNG under 1 MiB, copied byte for byte.
"""

import os
import shutil
from pathlib import Path

# Composition note: the crooked latte-art heart is the first-glance
# joke — it instantly shows the owl is half-asleep on the job, while
# the centered owl and cup keep the thumbnail readable at small size.
# Artwork itself is unchanged; this script only copies it byte for byte.


def main() -> None:
    source = Path(__file__).resolve().parent / "artwork.png"
    data = source.read_bytes()
    assert data[:8] == b"\x89PNG\r\n\x1a\n"
    assert len(data) <= 1024 * 1024
    # Gate: IHDR width/height must be exactly 1024x1024.
    assert int.from_bytes(data[16:20], "big") == 1024
    assert int.from_bytes(data[20:24], "big") == 1024
    output = Path("/output/entry.png")
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("wb") as fh:
        fh.write(data)
        fh.flush()
        os.fsync(fh.fileno())
    os.chmod(output, 0o644)


if __name__ == "__main__":
    main()
