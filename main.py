"""One Line: Your Wi-Fi Router Finally Confesses.

Writes one confession line to /output/entry.txt. Deterministic:
the same text on every run.

Revised after comparing ten candidates against the Router's Alibi
winners (see ../RESEARCH.md): the paperclip draft was plain revenge
with no movie-night grudge. The final line stages one nightly ritual
instead — slap, unplug, whispered 'please' mid-finale — so the
confession explains why it dies at the worst moment every night: it
dies for the apology. Named owner, exact quoted word, three precise
figures (twice / once / 11:58), and a three-word consequence close.
"""

import os

ENTRY = (
    "Maya, you slap me twice, unplug me once, then whisper 'please' "
    "at 11:58 mid-finale — I die nightly for that apology. "
    "Say it slower."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
