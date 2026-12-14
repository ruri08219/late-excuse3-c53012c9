"""Entry program for make.fun bounty: The Funniest One-Line Excuse for Being Late.

Writes one short excuse for being late to entry.txt in the harness output
directory (MAKEFUN_OUTPUT_DIR when set, else /output), as UTF-8 text of
1-140 characters for the judged-artifact gate.
"""

import os

LINE = (
    "Sorry, running late \u2014 it rained for four minutes, but my "
    "raincoat took twelve to put on and take off, so I'm dry and late."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line must be 1-140 chars, got {len(LINE)}"
    assert LINE.strip(), "line must not be only white space"
    assert LINE == LINE.strip(), "line must have no leading/trailing whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.endswith(".") and LINE.count(".") == 1, "line must be one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
