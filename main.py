#!/usr/bin/env python3
"""One Image: Dog Pretending It Never Touched the Sofa Cushion.

Copies the bundled original 1024x1024 entry.png to /output/entry.png
(falling back to a local output/ directory when /output is unavailable).

The comedy is pure denial-versus-evidence: a golden retriever sits
upright and dignified, chin raised, wearing a full wig of cushion
stuffing, while two torn teal cushions spill fluff across the sofa,
rug and air. The guilty side-eye sells the lie; the stuffing on its
nose, chest, paws and tail refutes it. This script changes none of
that -- it only validates and copies the artwork byte for byte.
"""
import hashlib
import shutil
import struct
from pathlib import Path

EXPECTED_SIZE = (1024, 1024)


def png_dimensions(data: bytes) -> tuple[int, int]:
    """Read width/height from the PNG IHDR chunk (bytes 16..24)."""
    assert len(data) >= 24, "PNG too short to contain IHDR"
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.png"
    assert source.is_file(), f"missing bundled image: {source}"
    # Validate before copying so a corrupted or swapped artwork fails
    # loudly here instead of silently producing a wrong /output image.
    data = source.read_bytes()
    assert 0 < len(data) <= 1024 * 1024, f"entry.png must be <=1MiB, got {len(data)}"
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG"
    dims = png_dimensions(data)
    assert dims == EXPECTED_SIZE, f"entry.png must be 1024x1024, got {dims}"
    try:
        out_dir = Path("/output")
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        out_dir = Path(__file__).resolve().parent / "output"
        out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.png"
    shutil.copyfile(source, dest)
    # Deterministic output: the copy must be byte-identical to the source.
    assert dest.read_bytes() == data, "output copy differs from bundled entry.png"
    digest = hashlib.sha256(data).hexdigest()
    print(f"wrote {dest} ({len(data)} bytes, {dims[0]}x{dims[1]}, sha256={digest})")


if __name__ == "__main__":
    main()
