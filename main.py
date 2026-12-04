"""One-line excuse entry for make.fun — One Line Only: The Late-for-Work Excuse Contest.

The entry is a single funny excuse for being late to work:

    My alarm and I had a long talk this morning, and we agreed I deserved five more minutes — it just never said how many times.

The line won a 10-candidate king-of-the-hill tournament judged pairwise by a
comedy critic (Caffeine router), weighing the laugh first, then the turn, the
tightness, the freshness and the clarity, per the bounty judge brief. It held
the hill through all nine rounds (7-5, 7-5, 7-5, 7-5, 8-5, 7-4, 7-5, 8-4,
7-5). The final against the snooze-button line split 2-2 across four
head-to-head matches, with whichever line was listed first winning 7-5 every
time — a pure order artifact — so the tie was broken by independent absolute
scoring (no pairwise comparison): the alarm line scored 21/25 vs the snooze
line's 20/25. Every judge call is recorded in tournament.jsonl.

Running this script writes exactly that one line (no trailing newline) to
/output/entry.txt. Deterministic, standard library only, no network, no secrets.

Verified 2026-12-04: two back-to-back runs produced byte-identical output
(124 chars / 126 bytes, sha256 77f196fb0dcc2ef1faefacb92f30b9e77ae309f76b7b7d20489cccee80360fe9).
"""

import os

LINE = "My alarm and I had a long talk this morning, and we agreed I deserved five more minutes — it just never said how many times."


def main():
    """Write the winning one-liner to /output/entry.txt."""
    assert isinstance(LINE, str)
    assert 1 <= len(LINE) <= 140, f"line must be 1-140 chars, got {len(LINE)}"
    assert "\n" not in LINE, "line must be a single line"
    assert sum(LINE.count(c) for c in ".!?") == 1, "line must be a single sentence"
    assert LINE[-1] in ".!?", "line must end with sentence punctuation"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
