#!/usr/bin/env python3
"""Write the one-line banana cake entry to entry.txt."""

import os
from pathlib import Path

# Draft wording — will be tightened before submission.
ENTRY = "One pound of ripe bananas, sugar, butter, eggs and flour, baked until golden and soft."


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
