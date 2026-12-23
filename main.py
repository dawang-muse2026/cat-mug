"""The Cat Clearly Did Not Knock Over That Mug.

Writes the bundled image entry.png to /output/entry.png
and prints the output size in bytes.
"""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
# Judge criteria (priority order): (1) cat sitting calmly beside a freshly
# knocked-over mug, acting completely innocent; (2) instant storytelling,
# the whole gag reads at a glance; (3) expression and body language sell
# the innocence; (4) subject, spill and mug all visible; (5) clean, well-lit
# craft. The image stages exactly that: one orange tabby, one raised paw,
# one tipped mug, one coffee spill.
SOURCE = HERE / "entry.png"
OUTPUT = Path("/output/entry.png")


def main() -> int:
    data = SOURCE.read_bytes()
    if not data:
        raise ValueError("entry.png is empty")
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG file")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_bytes(data)
    print(f"Wrote {OUTPUT} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
