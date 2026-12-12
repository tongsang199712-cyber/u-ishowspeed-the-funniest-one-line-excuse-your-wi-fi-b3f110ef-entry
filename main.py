"""The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping.

The router talks like a router: it blinked, the way its lights
blink, then it looked at its actual working conditions, fourteen
devices and the neighbour's microwave on the same band, and made a
choice. The twist is that the drop was not a failure but a small
act of self-preservation, and the last two words carry the joke
when the line is said out loud.
"""

import os

LINE = (
    "I didn't drop you; I blinked twice, saw 14 devices and your "
    "neighbour's microwave, and chose peace."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "gate: entry must be 1-200 characters"
    assert "\n" not in LINE, "brief: one line only"
    assert LINE == " ".join(LINE.split()), "tidy: no stray or doubled spaces"
    assert LINE.endswith("."), "brief: one complete sentence, full stop included"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"{LINE}  ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
