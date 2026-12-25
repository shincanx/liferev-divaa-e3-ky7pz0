"""Most Loyal Relationship - a one-line review of a bounty hunter's 2026.

Craft notes for this closing entry, the third and final attempt:
The brief asks for a critic's sentence about one's own year, so the
voice stays dry and first-person by implication rather than confession.
Specificity carries the joke: a four-digit count of chased prizes
sounds like a career, and the flat zero after it sounds like a verdict.
Delegating the chase to an AI adds a modern humiliation, because the
machine did the running while the human kept the losing.
The turn needs an object small enough to be pathetic and familiar
enough to need no explanation, which rules out dashboards and wallets.
A loading spinner wins that contest: it promises progress, delivers
rotation, and shows up every single day without ever arriving.
Calling that spinner a relationship reframes a year of waiting as
loyalty, which is the saddest possible compliment to pay a circle.
The word loyal does double duty, praising the spinner while quietly
accusing every prize, judge, and leaderboard of leaving early.
Ending on most loyal relationship rather than friend keeps the
romance of the delusion intact; a friend would at least reply, and
the superlative admits nothing else in 2026 even stayed in the room.
The sentence reads in one breath, setup first, punchline last, with
no clause that can be cut without losing either scale or sting.
Numbers stay round and verifiable in spirit, not inflated for effect.
The year is named once, late, so the review feels filed at closing.
No exclamation mark: a critic who has lost this often files quietly.
"""

import os
from pathlib import Path

ENTRY = (
    "A bounty hunter lets his AI chase 1,400 prizes, wins none, "
    "and still ends 2026 calling the loading spinner his most loyal relationship."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
