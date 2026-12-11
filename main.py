#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You.

Writes a single-line Yelp-style review, from the dog's point of view, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line: a 3-star review. The complaint is the human snoring like a dying
lawnmower and hiding the ball under the couch; the thing the dog keeps
coming back for is the toast crust the human drops "by accident" every
morning at six. One exact household ritual, dog reasoning end to end.
"""

import os
import shutil
import sys

REVIEW = (
    "\u2605\u2605\u2605\u2606\u2606 The human snores like a dying lawnmower "
    "and hides my ball under the couch, but every morning at six he drops "
    "his toast crust 'by accident.' I stay for the crust."
)


def clear_output_dir(path):
    """Remove only the CONTENTS of the output dir, never the dir itself.

    The grader may hand us a root-owned output dir inside a sticky parent,
    so deleting the directory itself can fail with EPERM. Nested dirs are
    removed, symlinks are unlinked (never followed), fifos/sockets unlinked.
    """
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.islink(target) or not os.path.isdir(target):
            os.unlink(target)
        else:
            shutil.rmtree(target)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    clear_output_dir(out_dir)

    entry_path = os.path.join(out_dir, "entry.txt")
    data = REVIEW.encode("utf-8")
    with open(entry_path, "wb") as fh:
        fh.write(data)

    # Read it back and verify byte for byte: single line, 1-199 chars,
    # UTF-8, not whitespace-only, no trailing newline.
    with open(entry_path, "rb") as fh:
        written = fh.read()
    if written != data:
        print("verification failed: entry.txt differs from REVIEW", file=sys.stderr)
        return 1
    text = written.decode("utf-8")
    if not (1 <= len(text) <= 199):
        print(f"verification failed: {len(text)} chars, need 1-199", file=sys.stderr)
        return 1
    if text != text.strip() or "\n" in text or "\r" in text:
        print("verification failed: not a single clean line", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} chars to {entry_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
