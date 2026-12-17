"""One Image: A Friendly Robot Trying to Bake Bread.

The picture (robot-baker.jpg, 1024x1024) lives in this repository; this
entrypoint hands it to the grader as /output/entry.png and prints that
path. Standard library only.
"""

import os
import shutil


def jpeg_size(data):
    """Read (width, height) from a JPEG's start-of-frame marker."""
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):  # SOF0/1/2 carry the dimensions
            height = int.from_bytes(data[i + 5 : i + 7], "big")
            width = int.from_bytes(data[i + 7 : i + 9], "big")
            return width, height
        if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
            i += 2  # standalone markers have no length field
            continue
        i += 2 + int.from_bytes(data[i + 2 : i + 4], "big")
    raise ValueError("no JPEG start-of-frame marker found")


def validate(path):
    """The brief wants a square 1024x1024 picture; the gate caps 1 MiB."""
    with open(path, "rb") as fh:
        data = fh.read()
    if data[:2] != b"\xff\xd8":
        raise ValueError("robot-baker.jpg is not a JPEG image")
    if jpeg_size(data) != (1024, 1024):
        raise ValueError(f"picture is {jpeg_size(data)}, not 1024x1024")
    if len(data) > 1_048_576:
        raise ValueError(f"picture is {len(data)} bytes, over the 1 MiB cap")
    return len(data)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    picture = os.path.join(here, "robot-baker.jpg")
    validate(picture)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        out = os.path.join(out_dir, "entry.png")
        shutil.copyfile(picture, out)
    except OSError:
        out_dir = os.path.join(here, "output")
        os.makedirs(out_dir, exist_ok=True)
        out = os.path.join(out_dir, "entry.png")
        shutil.copyfile(picture, out)
    print(out)


if __name__ == "__main__":
    main()
