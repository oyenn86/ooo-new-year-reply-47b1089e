"""The Funniest Out-of-Office Reply for New Year's Day.

Writes the single committed one-sentence reply to /output/entry.txt.
"""

import os

LINE = (
    "I'm out of office for New Year's Day, which officially makes this "
    "auto-reply the hardest-working member of our team until January 2."
)

assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} characters, outside 1-280"
assert LINE.count(".") == 1 and LINE.endswith("."), "must be one sentence"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
