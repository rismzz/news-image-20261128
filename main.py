#!/usr/bin/env python3
"""news-image-20261128 — verify entry.png and copy it to the output dir.

The broadsheet itself is rendered by render_frontpage.py (PIL, stdlib +
Pillow only, no network). This entrypoint only checks the shipped PNG:
magic bytes, IHDR chunk, 1024x1024 dimensions, size at most 1 MiB —
then copies it byte-for-byte to $MAKEFUN_OUTPUT_DIR/entry.png
(default /output), verifying the copy by sha256 and byte length.
Deterministic, stdlib only, no network, no randomness.
"""

import hashlib
import os
import struct
from pathlib import Path

MAX_BYTES = 1_048_576
EXPECTED_W, EXPECTED_H = 1024, 1024


def main() -> None:
    src = Path(__file__).resolve().parent / "entry.png"
    data = src.read_bytes()
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "not a PNG file"
    assert len(data) <= MAX_BYTES, f"entry.png is {len(data)} bytes (> 1 MiB)"
    assert data[8:12] != b"", "truncated PNG header"
    # IHDR chunk: length 13, type IHDR, then width/height as big-endian u32.
    ihdr_len = struct.unpack(">I", data[8:12])[0]
    assert ihdr_len == 13, f"IHDR length {ihdr_len} (expected 13)"
    assert data[12:16] == b"IHDR", "missing IHDR chunk"
    w, h = struct.unpack(">II", data[16:24])
    assert (w, h) == (EXPECTED_W, EXPECTED_H), f"dimensions {w}x{h}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.png"
    out.write_bytes(data)
    copied = out.read_bytes()
    assert copied == data, "copy mismatch"
    assert len(copied) == len(data), "copy length mismatch"
    sha = hashlib.sha256(copied).hexdigest()
    print(f"entry.png OK: {w}x{h}, {len(data)} bytes, sha256 {sha}")


if __name__ == "__main__":
    main()
