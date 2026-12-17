"""Write the pillow's midnight text to entry.txt (1-140 chars, period).

The joke: the lost earbud is in the pillowcase still playing
true crime, so three nights in the pillow suspects the mattress.
"""

import os
from pathlib import Path

ENTRY = (
    "Found your earbud in my pillowcase, still playing true crime; "
    "three nights in, I suspect the mattress did it."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"entry.txt: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
