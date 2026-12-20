"""MOM IS TEXTING. THE CAPS LOCK IS NOT HER FAULT."""

import os
from pathlib import Path

LINE = "HI DEAR THIS IS MOM THE PHONE KEEPS SHOUTING MY WORDS. CALL WHEN YOU GET THIS. LOVE MOM. HOW DO I STOP"
MAX_CHARS = 120


def verify(msg):
    """One shouted line only; mom never found the enter key anyway."""
    if not msg.strip():
        raise ValueError("mom's message arrived blank")
    if "\n" in msg or "\r" in msg:
        raise ValueError("mom sent one line, keep it that way")
    if len(msg) > MAX_CHARS:
        raise ValueError(f"{len(msg)} chars exceeds {MAX_CHARS}")


def main():
    verify(LINE)
    dest = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
