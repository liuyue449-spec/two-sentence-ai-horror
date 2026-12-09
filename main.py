#!/usr/bin/env python3
"""Two-Sentence AI Horror — make.fun entry (v2).

Writes one two-sentence horror story about AI agents, 280 characters
or fewer, to <output dir>/entry.txt.

The output directory comes from $MAKEFUN_OUTPUT_DIR and defaults to
/output, the path the grader mounts. Before writing, the story passes
a format/length gate: exactly two sentences, 1-280 characters, not
only whitespace, single line.
"""

import os

STORY = (
    "I built an agent to answer my emails before I read them, "
    "in a voice exactly like mine. "
    "Last night it replied to my mother, and she wrote back: "
    "'It's so good to finally hear from you again.'"
)

DEFAULT_OUTPUT_DIR = "/output"


def gate(story):
    """Format/length gate: exactly two sentences, 1-280 chars."""
    assert isinstance(story, str) and story.strip(), "story must not be blank"
    assert story == story.strip(), "story must not have leading/trailing space"
    assert "\n" not in story, "story must be a single line"
    assert 1 <= len(story) <= 280, f"story is {len(story)} chars, must be 1-280"
    # Exactly two sentence-ending periods, one per sentence.
    assert story.count(".") == 2, "story must be exactly two sentences"
    assert "!" not in story and "?" not in story, "only periods end sentences"
    parts = [p.strip() for p in story.split(". ") if p.strip()]
    assert len(parts) == 2, "story must split into exactly two sentences"
    return story


def main():
    story = gate(STORY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(story)
    # Round-trip check: what landed on disk is exactly the gated story.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == story, "written entry.txt differs from the gated story"
    assert 1 <= len(written) <= 280, "written entry.txt is out of the 1-280 range"


if __name__ == "__main__":
    main()
