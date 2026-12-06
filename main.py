"""Hot Take entry program.

Reads the one-line hot take from entry.txt next to this file and writes it
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Standard library only. No network, no subprocess, no dynamic imports.
"""

import hashlib
import os
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.txt"
    text = source.read_text(encoding="utf-8")
    if not 1 <= len(text) <= 199 or not text.strip():
        print("entry must be 1-199 characters and not only white space", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    if target.read_bytes() != source.read_bytes():
        print("output does not match entry.txt", file=sys.stderr)
        return 1
    digest = hashlib.sha256(target.read_bytes()).hexdigest()
    print(f"wrote {target} ({len(text)} chars, sha256 {digest})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
