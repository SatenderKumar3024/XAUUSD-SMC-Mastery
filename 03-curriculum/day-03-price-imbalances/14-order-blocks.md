<!-- Generated from curriculum.json by scripts/build-docs.py. Do not edit by hand. -->
# 14 · Order Blocks

> **What is an order block?** It is the last opposite candle before a strong move that breaks structure. Traders watch to see if price reacts when it returns.

| Topic | Module | Level | Timeframes |
|---|---|---|---|
| 14 of 30 | Day 3: Price Zones and Imbalances | Intermediate | H4, H1, M15 and M5. |

![Order Blocks: conceptual diagram](../../06-visual-knowledge/svg/topic-14.svg)

## Learning objective

Mark order blocks by one fixed rule.

## Learn these first

[05 Structural Transitions: BOS, CHoCH & MSS](../day-01-market-foundations/05-structural-transitions.md) · [09 Liquidity Sweeps & Runs](../day-02-liquidity-intelligence/09-liquidity-sweeps-runs.md) · [12 Fair Value Gap](../day-03-price-imbalances/12-fair-value-gap.md)

## Words to know

| Word | Plain meaning |
|---|---|
| **Bullish order block** | The last down candle before a strong rise. |
| **Bearish order block** | The last up candle before a strong fall. |
| **Fresh** | Price has not come back to it yet. |
| **Mitigated** | Price has already returned to it. |
| **Invalid** | Price has closed right through it. |

## Subtopics

| # | Subtopic | What it means |
|---:|---|---|
| 14.1 | Bullish order block | The last down candle before a strong rise. |
| 14.2 | Bearish order block | The last up candle before a strong fall. |
| 14.3 | Origin-candle selection | A rule for which candle counts. |
| 14.4 | Multi-candle blocks | Several opposite candles treated as one block. |
| 14.5 | Body or full-range zone | Use the body or the full candle, but never switch. |
| 14.6 | Mean threshold (50%) | The block’s 50% line. |
| 14.7 | Qualifying displacement | The move away must meet your strength rule. |
| 14.8 | Fresh or mitigated block | Whether price has returned yet. |
| 14.9 | Block invalidation | A close through the far side ends it. |
| 14.10 | Block qualification | Strong move, broken structure and a clear origin candle, all three. |

## How it works

The block marks where a strong move began. The idea that orders remain there is a guess.

## Why it matters for XAUUSD

H4 blocks on gold can be wide, which changes the stop distance and size.

## What to look for on the chart

- A strong move that breaks structure
- The last opposite candle before it
- Whether price has returned

## Rules to apply

These are starting rules for practice, not optimised settings.

1. Require displacement and a close through structure.
2. Use the full candle, high to low, every time.
3. Date the block at the confirming candle, not at the block itself.

| Supports it | Cancels it |
|---|---|
| All conditions are complete at the confirming close. | A close beyond the far side. |

## Practice

Mark ten order blocks before you see what happens next. Then record every result, good and bad.

## Common mistake

The name sounds official, but a candle cannot prove that a bank left orders there.

## Limits

Dating a block too early leaks future information into tests.

## Evidence, claim by claim

| Claim | Grade |
|---|---|
| A block can be defined by rule. | **B** · Practitioner framework |
| Unfilled bank orders sit in the block. | **C** · Unverified hypothesis |

## Checkpoint

- [ ] Mark 30 blocks before seeing any reaction.
- [ ] I can explain this topic in my own words.

## Sources

- [Huddleston, M. (2022): 2022 ICT Mentorship, Episode 6](https://www.youtube.com/watch?v=Bkt8B3kLATQ)
- [GifariKemal: Look-ahead leak in an order-block backtest (issue 4)](https://github.com/GifariKemal/xaubot-ai/issues/4)

## Related topics

- [15 Advanced Block Models](../day-03-price-imbalances/15-advanced-block-models.md)
- [16 Dealing Range & Relative Valuation](../day-04-market-context/16-dealing-range.md)
- [22 SMC Reversal Model](../day-05-execution-models/22-reversal-model.md)
- [23 SMC Continuation Model](../day-05-execution-models/23-continuation-model.md)

## Revision history

| Version | Date | Change |
|---|---|---|
| 0.9.1 | 2026-12-24 | Added subtopics: Block qualification |
| 0.9.0 | 2026-12-24 | First version |

---

← [13 Advanced Imbalance Models](../day-03-price-imbalances/13-advanced-imbalances.md) | [Day 3](README.md) | [15 Advanced Block Models](../day-03-price-imbalances/15-advanced-block-models.md) →
