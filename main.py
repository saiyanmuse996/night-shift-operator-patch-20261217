"""Mission patch for the operator who keeps the night shift running."""

import os
import shutil
import struct

PATCH_DIR = os.path.dirname(os.path.abspath(__file__))
PATCH_PICTURE = os.path.join(PATCH_DIR, "patch.png")


def verify_patch(path):
    """Sleeve-ready means 1024x1024, PNG, and under one mebibyte."""
    byte_count = os.path.getsize(path)
    if not 0 < byte_count <= 1_048_576:
        raise ValueError(f"patch is {byte_count} bytes, over the limit")
    with open(path, "rb") as picture:
        header = picture.read(24)
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("bundled patch is not a PNG")
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != (1024, 1024):
        raise ValueError(f"patch is {width}x{height}, not 1024x1024")
    return byte_count


def duty_desk():
    """Write to /output in the sandbox, otherwise to a local folder."""
    try:
        os.makedirs("/output", exist_ok=True)
        probe = "/output/.operator-probe"
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("on duty")
        os.remove(probe)
        return "/output"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return "output"


def report_for_duty():
    expected = verify_patch(PATCH_PICTURE)
    destination = os.path.join(duty_desk(), "entry.png")
    shutil.copyfile(PATCH_PICTURE, destination)
    filed = verify_patch(destination)
    assert filed == expected
    return destination, filed


if __name__ == "__main__":
    where, size = report_for_duty()
    # Crescent visor, console lit, coffee steaming: readable at patch size.
    print(where, size, "bytes: night shift operator, patch sewn on")
