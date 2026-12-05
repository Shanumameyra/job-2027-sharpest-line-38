"""Your Job in 2027: The Sharpest Line.

Writes one single line (a prediction/roast about what AI does to one
specific job by 2027) to /output/entry.txt, with no trailing newline so the
character count is exact. Standard library only, fully deterministic.
"""

import os

LINE = (
    "By 2027 the cashier will be a self-checkout that still flashes "
    "'unexpected item in the bagging area' \u2014 only now nobody comes "
    "to fix it."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    # Gate mirror: 1-140 characters, one line, not only whitespace.
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
    except OSError as exc:
        raise SystemExit("cannot write %s: %s" % (OUTPUT_PATH, exc))


if __name__ == "__main__":
    main()
