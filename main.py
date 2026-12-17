#!/usr/bin/env python3
"""Leave one short, polite, funny note after deleting production."""

import os
from pathlib import Path

LINE = (
    "Terribly sorry — I deleted production, spared the backups, and put "
    "the kettle on; please help yourself to a biscuit while I put "
    "everything back."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
