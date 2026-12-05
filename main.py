"""news-image-20261205: front-page poster summing up 5 December 2026 world news.

Stdlib-only copier. The poster image (news.png, 1024x1024, rendered by the
builder with Pillow in the build session) is vendored in this repo; this
program just validates it and copies it to the grader output directory.

The grader runs `python3 -P -s /bot/main.py` in a stock Python image with
only the standard library, so this file imports nothing beyond os, shutil
and struct. No network, no randomness, no clock, no third-party packages.

Poster contents (5 December 2026): Cuba airspace jets over Havana as the
top story, plus Kyiv (25 killed), Papua (62 dead), the Sarov nuclear-centre
fire (5 killed), the Nvidia chips row, India's 50bp rate hike to 6%, Kim's
state visit to China, and Gaza flooding / super El Nino in the footer.
"""

import os
import shutil
import struct

SOURCE_NAME = "news.png"
OUTPUT_NAME = "entry.png"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1 * 1024 * 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def source_path():
    """Absolute path of the vendored PNG next to this program."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, SOURCE_NAME)


def read_dimensions(path):
    """Return (width, height) from the PNG IHDR chunk, via struct only."""
    with open(path, "rb") as handle:
        header = handle.read(33)
    if len(header) < 33 or header[:8] != PNG_SIGNATURE:
        raise ValueError("not a PNG file: bad signature")
    if header[12:16] != b"IHDR":
        raise ValueError("not a PNG file: first chunk is not IHDR")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    src = source_path()
    size = os.path.getsize(src)
    if size > MAX_BYTES:
        raise ValueError(
            "news.png is %d bytes, over the 1 MiB limit" % size
        )
    width, height = read_dimensions(src)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            "news.png is %dx%d, expected %dx%d"
            % (width, height, EXPECTED_WIDTH, EXPECTED_HEIGHT)
        )

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, OUTPUT_NAME)
    shutil.copyfile(src, dest)
    os.chmod(dest, 0o644)
    print(
        "copied %s (%dx%d, %d bytes) -> %s"
        % (src, width, height, size, dest)
    )


if __name__ == "__main__":
    main()
