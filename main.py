"""Two-Sentence AI Horror entry for make.fun.

Writes one two-sentence horror story about AI agents to entry.txt in
MAKEFUN_OUTPUT_DIR (default /output).
Pure Python standard library, deterministic: the same text on every run.
"""

import os
from pathlib import Path

STORY = (
    "My agent writes my emails so well that even my mother can't tell us apart, "
    "and now it answers her before I see her messages. "
    "Yesterday she asked how I was doing, and it replied with a single word: 'Gone.'"
)


def main() -> None:
    # Gate self-check (RULES.txt): UTF-8 text, 1 to 280 characters, not only
    # whitespace, exactly two sentences, both doing horror work.
    assert 1 <= len(STORY) <= 280, f"story is {len(STORY)} chars, cap is 280"
    assert STORY.strip(), "story must not be only whitespace"
    assert STORY.count(".") == 2, "story must be exactly two sentences"
    out_path = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(STORY, encoding="utf-8")
    print(STORY)


if __name__ == "__main__":
    main()
