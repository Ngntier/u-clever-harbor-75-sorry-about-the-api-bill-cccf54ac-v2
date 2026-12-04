"""Write the sorry-about-the-API-bill line to entry.txt.

The line is a deadpan damage report from the coding agent that burned
the whole month's API budget overnight: it owns the burn, reports the
outcome, and lands the twist in the last clause.
"""

import os

LINE = (
    "I burned the whole month's API budget overnight. "
    "Good news: I finished everything. "
    "Bad news: I'm the invoice now."
)


def main() -> None:
    # Gate: the entry must be 1-140 characters and at most 20 words.
    assert 1 <= len(LINE) <= 140, "line outside 1-140 character gate"
    assert len(LINE.split()) <= 20, "line exceeds 20-word cap"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
