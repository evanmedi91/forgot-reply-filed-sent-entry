"""Filed Under Sent -- one-line excuse for forgetting to reply.

Writes exactly one sentence (151 characters, inside the 1-200
gate) to /output/entry.txt. The joke is the filing system: the
reply was composed, approved with a nod, and archived as sent
by a brain that has run the same scam since 2019. Revised
after a local run to keep the sentence at 151 characters.
"""

import os

LINE = (
    "Sorry, I read your text, composed a perfect reply in my "
    "head, nodded at it, and filed it under 'sent' — my brain "
    "has been running that scam since 2019."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(LINE) <= 200
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
