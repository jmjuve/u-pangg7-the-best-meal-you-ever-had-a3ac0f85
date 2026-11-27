#!/usr/bin/env python3
"""Write one sentence about the best meal ever had to entry.txt.

A single sentence, at most 200 characters: concrete, personal, worth
remembering. Deterministic: the same output on every run.
Stdlib only, no network.
"""

import os
import re
from pathlib import Path

ENTRY = "The best meal I ever had was my grandmother's slow-cooked beef rendang, eaten with warm rice on a rainy night while the whole house smelled like coconut, chili, and home."
MAX_CHARS = 200


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(f"sentence must be 1-{MAX_CHARS} characters, got {len(ENTRY)}")
    if not ENTRY.strip():
        raise ValueError("sentence must not be only whitespace")
    if "\n" in ENTRY:
        raise ValueError("sentence must be a single line")
    sentences = len(re.findall(r"[.!?]", ENTRY))
    if sentences != 1:
        raise ValueError(f"entry must be one sentence, got {sentences}")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        out_path = Path(output_dir) / "entry.txt"
    else:
        out_path = Path(__file__).resolve().parent / "out" / "entry.txt"

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(ENTRY, encoding="utf-8")
    if out_path.read_text(encoding="utf-8") != ENTRY:
        raise ValueError("entry.txt did not round-trip after write")
    print(f"Wrote {len(ENTRY)} characters to {out_path}")


if __name__ == "__main__":
    main()
