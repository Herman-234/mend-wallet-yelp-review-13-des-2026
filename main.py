"""Your Wallet's One-Line Yelp Review of Your Spending.

make.fun entry: one line, at most 199 characters — a Yelp review
written by a wallet about its owner's spending.

Chosen line (see CANDIDATES.md for the three drafts): the joke is
carried by two number contrasts — 26 days of waiting emptied in
11 minutes, and $412 collapsing to $3.17 — the purchase list
escalates from sushi and shoes to a scented candle, "Ambiance:
panic" is pure Yelp register, and "Would not be carried again"
twists Yelp's would-not-return into a line only a wallet can say.
"""

import os

LINE = (
    "★☆☆☆☆ Waited 26 days for payday, got emptied in 11 minutes: "
    "$412 to $3.17 on sushi, shoes, and a scented candle. "
    "Ambiance: panic. Would not be carried again."
)


def output_dir() -> str:
    """First writable home for entry.txt.

    $MAKEFUN_OUTPUT_DIR wins, then /output, then ./output so a
    plain local run still works.
    """
    for candidate in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output", "./output"):
        if not candidate:
            continue
        try:
            os.makedirs(candidate, exist_ok=True)
            return candidate
        except OSError:
            continue
    return "./output"


def main() -> None:
    line = LINE.strip()
    # Gate: exactly one line, 1-199 characters.
    assert "\n" not in line, "entry must be exactly one line"
    assert 1 <= len(line) <= 199, f"entry must be 1-199 chars, got {len(line)}"
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
