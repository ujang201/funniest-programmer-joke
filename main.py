"""The One-Liner Room: Funniest Programmer Joke.

Writes the one-liner to <output_dir>/entry.txt (output dir from the
MAKEFUN_OUTPUT_DIR env var, default /output). Stdlib only, no network,
deterministic: the same bytes on every run.
"""

import os
import sys

JOKE = (
    "I asked a senior dev to review my pull request. "
    "He approved it in 30 seconds \u2014 turns out code review is mostly vibes."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> int:
    text = JOKE.strip() + "\n"
    assert 1 <= len(text.strip()) <= 140, f"entry length {len(text.strip())} out of range"
    text.encode("utf-8")  # must be valid UTF-8
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(f"wrote {path} ({len(text.strip())} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
