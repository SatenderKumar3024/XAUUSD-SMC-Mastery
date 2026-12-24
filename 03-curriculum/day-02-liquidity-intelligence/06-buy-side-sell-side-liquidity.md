<!-- Generated from curriculum.json by scripts/build-docs.py. Do not edit by hand. -->
# 06 · Buy-Side & Sell-Side Liquidity

> **Where are other traders’ orders likely to be?** Many traders put stop orders just above old highs and just below old lows. SMC calls these areas liquidity.

| Topic | Module | Level | Timeframes |
|---|---|---|---|
| 06 of 30 | Day 2: Liquidity Architecture | Intermediate | H4, H1, M15 and M5. |

![Buy-Side & Sell-Side Liquidity: conceptual diagram](../../06-visual-knowledge/svg/topic-06.svg)

## Learning objective

Explain what SMC means by liquidity and what is only assumed.

## Learn these first

[02 Market Microstructure & Order Mechanics](../day-01-market-foundations/02-market-microstructure.md) · [05 Structural Transitions: BOS, CHoCH & MSS](../day-01-market-foundations/05-structural-transitions.md)

## Words to know

| Word | Plain meaning |
|---|---|
| **Liquidity** | In SMC: places where many orders probably sit. |
| **Buy-side (BSL)** | Likely buy orders above old highs. |
| **Sell-side (SSL)** | Likely sell orders below old lows. |
| **Stop-loss** | An order that closes your trade to limit a loss. |
| **Stop cascade** | Stops trigger one after another and speed up the move. |

## Subtopics

| # | Subtopic | What it means |
|---:|---|---|
| 6.1 | Buy-side liquidity (BSL) | Buy orders assumed to sit above old highs. |
| 6.2 | Sell-side liquidity (SSL) | Sell orders assumed to sit below old lows. |
| 6.3 | Resting buy stops | Orders that buy if price rises to a level. |
| 6.4 | Resting sell stops | Orders that sell if price falls to a level. |
| 6.5 | Protective or breakout stops | Some stops close trades; others open new ones. |
| 6.6 | Stop-loss clustering | Research on currency orders found stops grouped at certain prices. |
| 6.7 | Stop-cascade mechanics | Triggered stops can push price into more stops. |
| 6.8 | Take-profit clusters | Profit-taking orders tend to gather at round numbers. |
| 6.9 | Observed vs inferred orders | An exchange book is observed; chart “liquidity” is a guess. |

## How it works

Stops become market orders when touched. If many sit together, triggering them can speed up a move.

## Why it matters for XAUUSD

Old highs, old lows and round numbers on gold are natural places to expect such orders.

## What to look for on the chart

- Confirmed swing highs and lows
- Round numbers nearby
- Whether price has already traded through

## Rules to apply

These are starting rules for practice, not optimised settings.

1. Mark buy-side above confirmed highs and sell-side below confirmed lows.
2. Write “inferred” beside every level.
3. Do not use the word liquidity as a prediction.

| Supports it | Cancels it |
|---|---|
| Price reaches the level and activity clearly changes. | Price drifts through with no change in pace. |

## Practice

Mark five old highs and five old lows. Label each buy-side or sell-side.

## Common mistake

You are guessing where orders sit. A normal gold chart cannot show them.

## Limits

The stop-loss research covers currencies, not retail gold charts.

## Evidence, claim by claim

| Claim | Grade |
|---|---|
| Stop orders cluster and can feed fast moves in currency markets. | **A** · Established knowledge |
| Gold shows effects around round numbers. | **A** · Established knowledge |
| Price must travel to liquidity. | **C** · Unverified hypothesis |

## Checkpoint

- [ ] Classify 20 locations correctly and explain the order types behind them.
- [ ] I can explain this topic in my own words.

## Sources

- [Osler, C. (2002): Stop-Loss Orders and Price Cascades in Currency Markets, NY Fed Staff Report 150](https://www.newyorkfed.org/research/staff_reports/sr150)
- [Aggarwal, R. and Lucey, B. (2007): Psychological barriers in gold prices? Review of Financial Economics 16(2)](https://econpapers.repec.org/RePEc:wly:revfec:v:16:y:2007:i:2:p:217-230)

## Related topics

- [07 Liquidity Pool Mapping](../day-02-liquidity-intelligence/07-liquidity-pool-mapping.md)

## Revision history

| Version | Date | Change |
|---|---|---|
| 0.9.0 | 2026-12-24 | First version |

---

← [05 Structural Transitions: BOS, CHoCH & MSS](../day-01-market-foundations/05-structural-transitions.md) | [Day 2](README.md) | [07 Liquidity Pool Mapping](../day-02-liquidity-intelligence/07-liquidity-pool-mapping.md) →
