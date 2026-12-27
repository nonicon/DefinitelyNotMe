"""Definitely Not Me: one blameless cat, one completely wrecked sofa.

The entry image ships beside this program as ``entry.png``. At grade time
this standard-library-only program verifies the PNG header and dimensions,
then copies the finished image to the output directory as ``entry.png``.
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
MAX_SIDE = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def verify_png(path):
    """Check that ``path`` is a whole PNG within the size gate."""
    size = os.path.getsize(path)
    if size == 0 or size > MAX_BYTES:
        raise ValueError(f"entry.png is {size} bytes, outside the gate")
    with open(path, "rb") as handle:
        header = handle.read(24)
    if len(header) < 24 or not header.startswith(PNG_SIGNATURE):
        raise ValueError("entry.png does not start with a PNG signature")
    if header[12:16] != b"IHDR":
        raise ValueError("entry.png is missing its IHDR chunk")
    width, height = struct.unpack(">II", header[16:24])
    if not (0 < width <= MAX_SIDE and 0 < height <= MAX_SIDE):
        raise ValueError(f"entry.png is {width}x{height}, outside the gate")
    return width, height, size


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    width, height, size = verify_png(source)

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    # Clear only the contents: the output directory itself may be a mount
    # point in the grader, so it must never be removed.
    for name in os.listdir(output_dir):
        child = os.path.join(output_dir, name)
        if os.path.isdir(child) and not os.path.islink(child):
            shutil.rmtree(child)
        else:
            os.remove(child)

    destination = os.path.join(output_dir, "entry.png")
    shutil.copyfile(source, destination)
    verify_png(destination)
    print(f"Wrote {destination}: {width}x{height} PNG, {size} bytes.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
