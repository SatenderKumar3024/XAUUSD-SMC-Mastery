<!-- Generated from curriculum.json by scripts/build-docs.py. Do not edit by hand. -->
# 09 · Liquidity Sweeps & Runs

> **Price crossed a level. Is it a trap or a real break?** Wait for the close. If price pokes through and closes back inside, it is a sweep. If it stays outside, it is a run.

| Topic | Module | Level | Timeframes |
|---|---|---|---|
| 09 of 30 | Day 2: Liquidity Architecture | Intermediate | M15, M5 and M1. |

![Liquidity Sweeps & Runs: conceptual diagram](../../06-visual-knowledge/svg/topic-09.svg)

## Learning objective

Tell a sweep from a run using closes.

## Learn these first

[05 Structural Transitions: BOS, CHoCH & MSS](../day-01-market-foundations/05-structural-transitions.md) · [08 Internal & External Range Liquidity](../day-02-liquidity-intelligence/08-range-liquidity.md)

## Words to know

| Word | Plain meaning |
|---|---|
| **Sweep** | Price crosses a level, then closes back inside. |
| **Run** | Price crosses a level and keeps closing beyond it. |
| **Acceptance** | Price is comfortable staying past the level. |
| **Rejection** | Price is quickly pushed back. |
| **Confirmation window** | How many candles you wait before you decide. |

## Subtopics

| # | Subtopic | What it means |
|---:|---|---|
| 9.1 | Level penetration | Price trades past the level. |
| 9.2 | Close back inside | The candle finishes back on the original side. |
| 9.3 | Bullish sweep | A low is swept and price closes back above it. |
| 9.4 | Bearish sweep | A high is swept and price closes back below it. |
| 9.5 | Liquidity run | Price passes the level and keeps going. |
| 9.6 | Breakout acceptance | Several closes beyond the level. |
| 9.7 | Penetration depth in ATR | How far price went past, measured in ATR. |
| 9.8 | Confirmation window | The number of candles allowed for the close back. |
| 9.9 | Double sweeps | The level is swept twice before any reaction. |
| 9.10 | Sweep identification test | Level first, crossing second, close third, all inside the window. |
| 9.11 | Sweep invalidation | Two closes in a row beyond the level cancel the sweep reading. |

## How it works

Crossing a level triggers orders. Whether price then holds or returns is only visible after the close.

## Why it matters for XAUUSD

Gold crosses session extremes often, so guessing early is expensive.

## What to look for on the chart

- A marked level
- A trade beyond it
- Where the candle closes

## Rules to apply

These are starting rules for practice, not optimised settings.

1. Sweep: beyond the level, then a close back inside within three candles.
2. Run: two closes in a row beyond the level.
3. Everything else: unclear.

| Supports it | Cancels it |
|---|---|
| The written condition is met within the window. | A later close on the other side. |

## Practice

Find ten times price crossed the previous day’s high or low. Sort them: sweep, run or unclear.

## Common mistake

A sweep does not promise a reversal. Price can sweep, pause and then carry on.

## Limits

The three-candle window is a starting choice, not an optimised value.

## Evidence, claim by claim

| Claim | Grade |
|---|---|
| Fast moves can follow stop clusters. | **A** · Established knowledge |
| A sweep makes a reversal more likely on gold. | **C** · Unverified hypothesis |

## Checkpoint

- [ ] Classify 30 crossings with no change of rule.
- [ ] I can explain this topic in my own words.

## Sources

- [Osler, C. (2002): Stop-Loss Orders and Price Cascades in Currency Markets, NY Fed Staff Report 150](https://www.newyorkfed.org/research/staff_reports/sr150)
- [Babayans, K. (2026): Is There Timing in Smart Money? (working paper)](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7608245)
- [Huddleston, M. (2022): 2022 ICT Mentorship, Episode 6](https://www.youtube.com/watch?v=Bkt8B3kLATQ)

## Related topics

- [10 Inducement & Failed-Move Traps](../day-02-liquidity-intelligence/10-inducement-failed-moves.md)
- [14 Order Blocks](../day-03-price-imbalances/14-order-blocks.md)
- [19 Power of Three & Price-Delivery Cycles](../day-04-market-context/19-power-of-three.md)
- [22 SMC Reversal Model](../day-05-execution-models/22-reversal-model.md)

## Revision history

| Version | Date | Change |
|---|---|---|
| 0.9.1 | 2026-12-24 | Added subtopics: Sweep identification test, Sweep invalidation |
| 0.9.0 | 2026-12-24 | First version |

---

← [08 Internal & External Range Liquidity](../day-02-liquidity-intelligence/08-range-liquidity.md) | [Day 2](README.md) | [10 Inducement & Failed-Move Traps](../day-02-liquidity-intelligence/10-inducement-failed-moves.md) →
