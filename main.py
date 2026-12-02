#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown — entry program.

Loads the bundled kitten picture (kitten.jpg, shipped in this repository),
verifies it is a whole JPEG/PNG inside the competition gate
(<= 1,048,576 bytes, <= 1024x1024 px) and writes it to /output/entry.png
via an atomic temp-file + rename, so the judge always sees a complete file.

Standard library only. No network, no environment secrets, no generated
bytes: the picture is the asset file next to this script.
"""

import os
import struct
import sys

MAX_BYTES = 1_048_576
MAX_DIMENSION = 1024
ASSET_NAME = "kitten.jpg"
OUTPUT_PATH = "/output/entry.png"

JPEG_MAGIC = b"\xff\xd8\xff"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def read_jpeg_dimensions(data):
    """Return (width, height) of a JPEG by scanning for a SOF marker."""
    pos = 2
    while pos + 9 <= len(data):
        if data[pos] != 0xFF:
            pos += 1
            continue
        marker = data[pos + 1]
        if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
                      0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
            height, width = struct.unpack(">HH", data[pos + 5:pos + 9])
            return width, height
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            pos += 2
            continue
        length = struct.unpack(">H", data[pos + 2:pos + 4])[0]
        pos += 2 + length
    raise ValueError("no JPEG start-of-frame marker found")


def read_png_dimensions(data):
    """Return (width, height) of a PNG from its IHDR chunk."""
    if len(data) < 24 or data[12:16] != b"IHDR":
        raise ValueError("PNG is missing its IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def load_and_check_asset():
    """Read the bundled picture and check it against the gate."""
    asset_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              ASSET_NAME)
    if not os.path.isfile(asset_path):
        raise ValueError(
            "bundled picture %s is missing next to main.py" % ASSET_NAME)
    with open(asset_path, "rb") as handle:
        data = handle.read()

    if len(data) > MAX_BYTES:
        raise ValueError(
            "kitten picture is %d bytes, over the %d-byte gate"
            % (len(data), MAX_BYTES))

    if data.startswith(JPEG_MAGIC):
        kind = "JPEG"
        width, height = read_jpeg_dimensions(data)
    elif data.startswith(PNG_MAGIC):
        kind = "PNG"
        width, height = read_png_dimensions(data)
    else:
        raise ValueError("kitten picture is neither a JPEG nor a PNG")

    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        raise ValueError(
            "kitten picture is %dx%d, over the %dx%d gate"
            % (width, height, MAX_DIMENSION, MAX_DIMENSION))
    if width <= 0 or height <= 0:
        raise ValueError("kitten picture has non-positive dimensions")

    print("Loaded %s %s: %dx%d, %d bytes"
          % (ASSET_NAME, kind, width, height, len(data)))
    return data


def write_entry(data):
    """Write the picture atomically to /output/entry.png."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "wb") as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(tmp_path, OUTPUT_PATH)
    os.chmod(OUTPUT_PATH, 0o644)
    print("Wrote %s (%d bytes)" % (OUTPUT_PATH, len(data)))


def main():
    try:
        data = load_and_check_asset()
        write_entry(data)
    except (OSError, ValueError) as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
