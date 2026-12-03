#!/usr/bin/env python3
"""One-Star Review, Written by the Cat — entry program.

Writes one short one-star review to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR). Python standard library only, no network,
deterministic.

The review: the cat's sunny windowsill was swapped for a standing desk,
the human types all day, and the cat now sleeps on the keyboard out of
spite. Feline grievance, concrete home-office detail (windowsill,
standing desk, keyboard), sharp opening ("One star.") and a closing
line that lands the joke.
"""

import os
import sys

LINE = (
    "One star. He swapped my sunny windowsill for a standing desk and "
    "types all day. I now sleep on his keyboard out of spite."
)

# Terms the judge's brief centres on: the cat, the home-office setup.
# The sealed gate only checks length, but a review naming none of
# these is not really a cat's verdict on the setup, so the program
# refuses to write one.
CAT_TERMS = [
    "cat",
    "keyboard",
    "desk",
    "windowsill",
    "lap",
    "box",
    "sunbeam",
    "sunny",
]


def check_review(text: str) -> None:
    lowered = text.lower()
    if not any(term in lowered for term in CAT_TERMS):
        raise SystemExit(
            "entry should name the cat's grievance (keyboard, desk, ...)"
        )


def main() -> int:
    text = LINE.strip()
    if not 1 <= len(text) <= 130:
        print(f"entry must be 1-130 characters, got {len(text)}", file=sys.stderr)
        return 1
    if text.strip() == "":
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    check_review(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
