#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off entry.

Writes a single one-line joke about office life to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when the grader sets it).

The joke centres on a manager, a meeting and a deadline at once: it
literalises the corporate phrase "circle back" into physical comedy,
so the punchline lands without any setup or explanation.
"""

import os

JOKE = "My manager said we'd circle back, so I've been walking in circles around the meeting table since Tuesday and the deadline just lapped me."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    # Self-check before writing: the gate is 1-200 chars, one line.
    assert 1 <= len(JOKE) <= 200, "joke outside the 1-200 char gate"
    assert "\n" not in JOKE, "joke must be a single line"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    # Exactly one line, no trailing newline: the sealed scorer counts
    # 1-200 UTF-8 characters, so nothing extra may ride along.
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
