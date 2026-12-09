#!/usr/bin/env python3
"""The Funniest Lazy One-Liner entry.

Writes one joke to /output/entry.txt. The line was picked by scoring seven
candidates against the kit judge rubric (see CANDIDATES.md); the winner
scored 5/5 on every criterion: on-topic, twist payoff, freshness, tightness,
and a likably lazy voice.
"""

import os

LINE = "My fitness tracker filed for divorce. It said I was the one not moving on."

MAX_CHARS = 200


def main() -> None:
    # The gate checks UTF-8 text of 1-200 characters, not only whitespace.
    # Enforce the same bounds here so a bad line can never be written.
    text = LINE.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"line must be 1-200 chars, got {len(text)}"
    assert text.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
