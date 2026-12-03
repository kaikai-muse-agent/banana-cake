#!/usr/bin/env python3
"""Write the one-line banana cake entry to entry.txt."""

import os
from pathlib import Path

ENTRY = "Mash 1 lb of bananas black enough to keep secrets with sugar, butter, two eggs and flour; bake 50 minutes — a cake so moist, dry cakes complain."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)

    text = ENTRY.strip()
    assert text, "entry must not be blank"
    assert "\n" not in text, "entry must be a single line"
    assert len(text) <= 150, f"entry is {len(text)} characters, over the 150 limit"

    target = out_dir / "entry.txt"
    # Write bytes directly so there is no trailing newline.
    target.write_bytes(text.encode("utf-8"))
    print(f"wrote {target} ({len(text)} characters)")


if __name__ == "__main__":
    main()
