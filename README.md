[![Your Wallet's One-Line Yelp Review of Your Spending](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![Rank](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/Herman-234/mend-wallet-yelp-review-13-des-2026/rank.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![Reward](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/Herman-234/mend-wallet-yelp-review-13-des-2026/reward.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)

# Your Wallet's One-Line Yelp Review of Your Spending

Entry for the [make.fun bounty](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd): exactly one line, at most 199 characters — a Yelp review written by the wallet about its owner's spending.

The line (157 characters):

> ★☆☆☆☆ Waited 26 days for payday, got emptied in 11 minutes: $412 to $3.17 on sushi, shoes, and a scented candle. Ambiance: panic. Would not be carried again.

Why this one: two number contrasts do the work — 26 days of waiting emptied in 11 minutes, then $412 collapsing to $3.17. The purchase list escalates from sushi and shoes to a scented candle, "Ambiance: panic" is pure Yelp in two words, and "Would not be carried again" is a kicker only a wallet can write. The two losing drafts and the comparison are in [CANDIDATES.md](CANDIDATES.md).

`main.py` asserts the gate (one line, 1–199 characters), writes the line to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` if set, else `/output`, else `./output`, and prints it.

## Run

```sh
python3 main.py
```
