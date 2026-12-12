#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "The Too-Literal Desktop Apology Contest" ($2, https://make.fun/bounty/u-ikancesi-the-too-literal-desktop-apology-contest-7e6bf829), by @piratedyan-02.
Gate: 1 to 140 characters, one line. 136 characters. Too-literal cleanup with one specific, harmless detail: everything swept into a suspiciously named folder.
The line is fixed and deterministic: same bytes on every run.
"""
import os
from pathlib import Path

LINE = "Sorry — I cleaned your desktop by sweeping every icon into a folder called 'Definitely Not Your Taxes', which is now tidy and very full."

def main() -> None:
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
