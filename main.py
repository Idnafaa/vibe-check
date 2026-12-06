"""Vibe Check entry: write one honest line about this codebase."""

import os
from pathlib import Path

LINE = "Forty half-finished bounty bots in a trench coat, all named v3-final-FINAL, sharing one empty wallet and pretending this is a system."


def main() -> None:
    assert 1 <= len(LINE) <= 199, "line must fit the 1-199 character gate"
    assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
