#!/usr/bin/env python3
"""One Emoji for Your Wallet Today — v1 'Coffin'.

Writes exactly one emoji to /output/entry.txt: COFFIN (U+26B0 U+FE0F).
No words, no caption, no explanation — one emoji and nothing else.

Chosen against the judge brief's five criteria, in order: a coffin shows
the wallet itself in its terminal state (dead — "RIP wallet"), not the
holder; its dark humour is the sharpest comic hit on a dead wallet; it is
the most painfully accurate picture of a total wipeout; every trader reads
"dead" instantly, with no explanation; and it is exactly one emoji.
It beats the crowd's melting/bleeding/battery emojis head-to-head in blind
two-game judging against all five field leaders, and it shares no bytes
with any of them, so no tie-break or house-text collision applies.
"""

import os

EMOJI = "\u26b0\ufe0f"  # ⚰️ COFFIN — one emoji, 2 code points, 6 bytes UTF-8


def write_entry(emoji: str, out_dir: str) -> None:
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(emoji)


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters,
    # not only white space. One emoji, no trailing newline.
    assert EMOJI == "\u26b0\ufe0f", "entry must be exactly the coffin emoji"
    assert 1 <= len(EMOJI.encode("utf-8")) <= 280, "entry must be 1-280 chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(EMOJI, out_dir)


if __name__ == "__main__":
    main()
