#!/usr/bin/env python3
"""Cat Crime Scene: Wordless Comedy.

Writes the entry illustration to /output/entry.png.

The picture is a single wordless gag: a proud orange tabby sits bolt
upright beside the flowerpot it has just knocked over, chin lifted and
eyes sliding sideways in perfect innocence, while one paw still rests
on the overturned pot. A leaf stuck on its head, soil on its nose and
a trail of muddy paw prints give the culprit away without a single
word, caption or speech bubble.
"""

import os
import sys

MAX_BYTES = 1024 * 1024  # the gate's 1 MiB cap
# The shipped scene.jpg is 1024x1024, exactly at the gate's pixel cap,
# and the bytes written are identical on every run (deterministic).


def output_path() -> str:
    """Where the grader expects the picture, with a local fallback."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else "output"
    return os.path.join(out_dir, "entry.png")


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "scene.jpg"), "rb") as fh:
        picture = fh.read()

    if not picture.startswith(b"\xff\xd8"):
        raise ValueError("scene.jpg is not a JPEG")
    if len(picture) > MAX_BYTES:
        raise ValueError(f"picture is {len(picture)} bytes, over the 1 MiB cap")

    dest = output_path()
    os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)
    with open(dest, "wb") as fh:
        fh.write(picture)
    print(f"wrote {dest} ({len(picture)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
