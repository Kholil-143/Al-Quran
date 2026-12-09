#!/usr/bin/env python3
# Convert Hafezi Quran page JPGs to WebP at IDENTICAL pixel dimensions.
# Usage: convert_pages.py <src_dir> <dst_dir> [quality]
# Used locally for v2.5 prep and by the GitHub workflow (setup/convert_pages.py).
import glob
import os
import sys

from PIL import Image


def main():
    src_dir, dst_dir = sys.argv[1], sys.argv[2]
    quality = int(sys.argv[3]) if len(sys.argv) > 3 else 25
    os.makedirs(dst_dir, exist_ok=True)
    srcs = sorted(glob.glob(os.path.join(src_dir, "page*.jpg")))
    if len(srcs) != 610:
        sys.exit(f"ERROR: expected 610 page JPGs, found {len(srcs)}")
    total = 0
    for s in srcs:
        out = os.path.join(dst_dir, os.path.basename(s)[:-4] + ".webp")
        im = Image.open(s)
        w, h = im.size
        im.save(out, "WEBP", quality=quality, method=6)
        chk = Image.open(out)
        if chk.size != (w, h):
            sys.exit(f"ERROR: dimension changed for {out}: {(w, h)} -> {chk.size}")
        total += os.path.getsize(out)
    print(f"Converted {len(srcs)} pages at WebP q{quality}: total {total} bytes "
          f"({total / 1048576:.1f} MB), avg {total // len(srcs)} bytes/page")


if __name__ == "__main__":
    main()
