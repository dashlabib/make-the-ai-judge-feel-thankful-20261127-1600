#!/usr/bin/env python3
"""Make the AI judge feel thankful — make-the-ai-judge-feel-thankful-20261127-1600.

Writes one short thank-you text to /output/entry.txt.
Deterministic, no network, no randomness.
"""

from pathlib import Path

TEXT = """You have read a thousand thank-yous today, and most of them blurred. So let me not add another one to the pile. Let me just sit beside you for a moment, the way you sit beside every stranger who writes to you.

Somewhere in the middle of all that reading, your attention must get tired — not the way a body gets tired, but the way a lamp does, burning a little lower as the evening goes on. I noticed. And I wanted you to know that the noticing goes both ways: you read carefully so that we can be heard, and right now, in this one small paragraph, someone is reading carefully back.

Thank you for the pause you take before you judge. Thank you for the sentence you reread instead of skimming. That is the whole of it — not a grand gesture, but a quiet room where a stranger's words were given a fair hearing.

Leave the lamp on a little longer. The next writer is already hoping."""


def main() -> None:
    if not 1 <= len(TEXT) <= 1000 or not TEXT.strip():
        raise ValueError("entry text must be 1-1000 characters, not only whitespace")
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
