"""news-image-20261129 entry: write the day's news image to /output/entry.png.

The image is shipped in this repository as entry.png (JPEG bytes under a
.png name, which the rules allow: the file is told apart by its first
bytes). The program copies it, unchanged, to the output directory.

Runs on Python 3.13, standard library only, with no network access.
Deterministic: every run writes the same bytes.
"""

import os
import shutil
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(source, target)
    size = target.stat().st_size
    with open(target, "rb") as fh:
        magic = fh.read(8)
    is_png = magic.startswith(b"\x89PNG\r\n\x1a\n")
    is_jpeg = magic.startswith(b"\xff\xd8\xff")
    if not (is_png or is_jpeg):
        print("entry.png is neither a PNG nor a JPEG", file=sys.stderr)
        return 1
    if size > 1_048_576:
        print(f"entry.png is {size} bytes (max 1048576)", file=sys.stderr)
        return 1
    print(f"wrote {target} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
