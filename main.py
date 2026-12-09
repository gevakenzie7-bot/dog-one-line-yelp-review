#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review — make.fun entry.

Writes one short, funny Yelp review written by a dog about the
dishwasher to /output/entry.txt.
"""

import os
import sys

REVIEW = (
    "One star for the dishwasher. It hums, it steams, it smells like "
    "dinner — and then it gives me absolutely nothing. I waited forty "
    "minutes. All I got was a clean plate and trust issues."
)


def main() -> int:
    text = REVIEW.strip()
    if not text or len(text) > 200:
        print("review must be 1-200 characters", file=sys.stderr)
        return 1
    if "\n" in text:
        print("review must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    out_path = os.environ.get("ENTRY_OUTPUT", os.path.join(out_dir, "entry.txt"))
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(out_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
