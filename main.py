"""A Dog's One-Line Yelp Review — make.fun bounty entry.

Slug: u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9.

One fixed review, written by a dog, about a piece of dropped cheese.
Writes it to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Stdlib only, no network, deterministic: the same bytes on every run.
"""

import os
import sys

REVIEW = (
    "★★★★★ A piece of cheese fell from the sky and nobody claimed it. "
    "I ate it in 0.4 seconds. God is real and He drops snacks."
)

# Sealed gate for this bounty: /output/entry.txt must be UTF-8 text of
# 1-200 characters, not only whitespace. Check the text before writing
# and check the file after writing, so a bad run fails loudly instead
# of silently submitting an invalid entry.
MIN_CHARS = 1
MAX_CHARS = 200


def check_gate(text: str, where: str) -> None:
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        sys.exit(f"ERROR: {where} is {len(text)} chars, must be {MIN_CHARS}-{MAX_CHARS}")
    if not text.strip():
        sys.exit(f"ERROR: {where} is only whitespace")
    if "\n" in text or "\r" in text:
        sys.exit(f"ERROR: {where} must be a single line, no newlines")


def main() -> None:
    check_gate(REVIEW, "REVIEW")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(REVIEW)
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    check_gate(written, path)
    if written != REVIEW:
        sys.exit("ERROR: written file differs from REVIEW")
    print(f"wrote {len(REVIEW)} chars ({len(REVIEW.encode('utf-8'))} bytes) to {path}")


if __name__ == "__main__":
    main()
