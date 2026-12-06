"""One Line, No Mercy: Roast Your Codebase — a program that writes one
brutally honest, funny line roasting a messy codebase, to
/output/entry.txt (1-180 chars)."""

import os
from pathlib import Path

LINE = "After three years, this repo still has a 2,000-line god function named doStuff, 47 TODOs older than the interns, and a README that lies about all of it."
# One sentence, one specific mess: the god function, the fossil TODOs,
# and the lying README — no filler, no second sentence.


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
