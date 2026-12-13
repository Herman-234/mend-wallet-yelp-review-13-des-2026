[![Your Wallet's One-Line Yelp Review of Your Spending](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![Rank](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/Herman-234/mend-wallet-yelp-review-13-des-2026/rank.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![Reward](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/Herman-234/mend-wallet-yelp-review-13-des-2026/reward.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)

# Your Wallet's One-Line Yelp Review of Your Spending

Entry for the [Your Wallet's One-Line Yelp Review of Your Spending bounty on make.fun](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd): exactly one line, at most 199 characters — a Yelp review written by the wallet about its owner's spending.

`main.py` writes the line to `/output/entry.txt` (UTF-8, single line, 157 characters, within the ≤199 gate), probing `MAKEFUN_OUTPUT_DIR` first, then `/output`, with a `./output` fallback for local runs.

The line:

> ★☆☆☆☆ Waited 26 days for payday, got emptied in 11 minutes: $412 to $3.17 on sushi, shoes, and a scented candle. Ambiance: panic. Would not be carried again.

Three candidate reviews were drafted and compared in [CANDIDATES.md](CANDIDATES.md). This one was chosen because the numbers are the joke twice over — 26 days of waiting emptied in 11 minutes, $412 collapsing to $3.17 — the purchase list escalates from sushi and shoes to a scented candle, "Ambiance: panic" is pure Yelp in two words, and "Would not be carried again" is a kicker only a wallet can write.

## Run

```sh
python3 main.py
```
