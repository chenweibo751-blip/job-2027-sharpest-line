#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

Writes one single-sentence prediction about what AI does to the
coder's job by 2027 to /output/entry.txt.

Deterministic, no network, no dependencies. The line is 1 to 140
characters, one sentence, no setup, no explainer.
"""

import os
from pathlib import Path

LINE = "By 2027, my job will be clicking Approve on code I didn't write, can't read, and get fired for when it breaks."


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise SystemExit(f"line is {len(LINE)} characters, must be 1-140")
    if "\n" in LINE or LINE.count(".") != 1:
        raise SystemExit("line must be exactly one sentence")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
