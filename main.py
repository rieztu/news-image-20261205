"""news-image-20261205 entry: a front-page poster summing up 5 December 2026
world news.

The poster leads with a hero panel of Cuban jets over Havana, and covers
Kyiv, Papua, Sarov, Nvidia, the RBI, the Kim visit, and the Gaza floods.

This program is a stdlib-only copier. The poster itself, ``news.png``
(1024x1024, rendered with Pillow in the build session), is vendored in this
repository next to this script. When the grader runs the entry it validates
the poster (PNG signature, IHDR dimensions, file size) and copies it into
the grader output directory as ``entry.png``.

The grader runs ``python3 -P -s /bot/main.py`` in a stock Python image with
only the standard library available, so this script imports nothing beyond
``os``, ``shutil`` and ``struct``.
"""

import os
import shutil
import struct

SOURCE_NAME = "news.png"
OUTPUT_NAME = "entry.png"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1024 * 1024  # 1 MiB
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def source_path():
    """Absolute path of the vendored poster, next to this program."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, SOURCE_NAME)


def read_dimensions(path):
    """Return the (width, height) stored in a PNG file's IHDR chunk.

    Reads just the first 33 bytes: the 8-byte signature, the 4-byte IHDR
    length, the 4-byte ``IHDR`` tag, then the width and height as two
    big-endian unsigned 32-bit integers.
    """
    with open(path, "rb") as handle:
        head = handle.read(33)
    if len(head) < 33 or head[:8] != PNG_SIGNATURE:
        raise ValueError("not a PNG file: bad signature in %s" % path)
    if head[12:16] != b"IHDR":
        raise ValueError("not a PNG file: first chunk is not IHDR in %s" % path)
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main():
    """Validate the vendored poster and copy it to the grader output dir."""
    source = source_path()

    size = os.path.getsize(source)
    if size > MAX_BYTES:
        raise ValueError(
            "%s is %d bytes, over the %d byte limit" % (source, size, MAX_BYTES)
        )

    width, height = read_dimensions(source)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            "%s is %dx%d, expected %dx%d"
            % (source, width, height, EXPECTED_WIDTH, EXPECTED_HEIGHT)
        )

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, OUTPUT_NAME)
    shutil.copyfile(source, dest)
    os.chmod(dest, 0o644)

    print(
        "copied %s (%dx%d, %d bytes) to %s"
        % (source, width, height, size, dest)
    )


if __name__ == "__main__":
    main()
