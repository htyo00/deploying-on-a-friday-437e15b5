"""One-line entry: real pain, deploying on a Friday.

Writes the line to /output/entry.txt (MAKEFUN_OUTPUT_DIR overrides the
directory for local runs). Standard library only, no network.
"""
import os
from pathlib import Path

LINE = "I deployed on Friday at 4:59 p.m.; by 5:01, production had RSVP'd to my entire weekend."


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    assert 1 <= len(LINE) <= 140 and LINE.strip()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
