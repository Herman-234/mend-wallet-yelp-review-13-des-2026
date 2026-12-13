"""Your Wallet's One-Line Yelp Review of Your Spending.

Entry for the make.fun bounty
(u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd):
exactly one line, at most 199 characters — a Yelp review written
by the wallet about its owner.

The line is written to entry.txt in $MAKEFUN_OUTPUT_DIR when set,
else /output, else ./output for local runs.
"""

import os

# Winner of the 3 candidates in CANDIDATES.md: the 26-days vs 11-minutes
# contrast is the joke's structure, $412 -> $3.17 is the exact collapse,
# sushi/shoes/scented candle escalates to the absurd, "Ambiance: panic"
# is pure Yelp, and "Would not be carried again" only a wallet can say.
LINE = (
    "\u2605\u2606\u2606\u2606\u2606 Waited 26 days for payday, got emptied "
    "in 11 minutes: $412 to $3.17 on sushi, shoes, and a scented candle. "
    "Ambiance: panic. Would not be carried again."
)


def output_dir() -> str:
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
    assert "\n" not in line, "entry must be exactly one line"
    assert 1 <= len(line) <= 199, f"entry must be 1-199 chars, got {len(line)}"
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
