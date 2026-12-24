<!-- Generated from curriculum.json by scripts/build-docs.py. Do not edit by hand. -->
# 13 · Advanced Imbalance Models

> **What happens when gaps fail or overlap?** Some gaps change job, and some cross each other. Learn these three only after ordinary gaps feel easy.

| Topic | Module | Level | Timeframes |
|---|---|---|---|
| 13 of 30 | Day 3: Price Zones and Imbalances | Advanced | H1, M15 and M5. |

![Advanced Imbalance Models: conceptual diagram](../../06-visual-knowledge/svg/topic-13.svg)

## Learning objective

Tell the special gap types apart.

## Learn these first

[11 Displacement & Impulsive Price Delivery](../day-03-price-imbalances/11-displacement.md) · [12 Fair Value Gap](../day-03-price-imbalances/12-fair-value-gap.md)

## Words to know

| Word | Plain meaning |
|---|---|
| **Inversion (IFVG)** | Price closes through a gap, which may then act from the other side. |
| **Balanced range (BPR)** | The area where an up gap and a down gap overlap. |
| **Volume imbalance** | Two candle bodies do not touch, but their wicks do. |
| **Liquidity void** | A long, fast move with very little trading back and forth. |
| **Stacked gaps** | Several gaps in a row in the same direction. |

## Subtopics

| # | Subtopic | What it means |
|---:|---|---|
| 13.1 | Inversion FVG (IFVG) | A gap price closes through, then retests from the other side. |
| 13.2 | Balanced price range (BPR) | The shared area of an up gap and a down gap. |
| 13.3 | Liquidity void | A long one-way stretch with little overlap. |
| 13.4 | Volume imbalance | Bodies do not touch but wicks do; no volume data is used. |
| 13.5 | Opening gaps | A jump between one session’s close and the next open. |
| 13.6 | Stacked FVGs | Several gaps in the same direction. |
| 13.7 | Nested imbalances | A small-timeframe gap inside a larger one. |
| 13.8 | Overlap precedence | A written order for which label wins. |
| 13.9 | Repeated inversions | Gaps failing back and forth usually mean a choppy market. |

## How it works

Each type combines or changes ordinary gaps by a fixed sequence of events.

## Why it matters for XAUUSD

Useful for describing messy gold pullbacks, but it adds rules that can overfit.

## What to look for on the chart

- An existing ordinary gap
- A close through it, or an opposite gap overlapping it
- Bodies that do not touch

## Rules to apply

These are starting rules for practice, not optimised settings.

1. IFVG: a close through the gap, then a retest.
2. BPR: only the shared area of two opposite gaps.
3. Apply one label per area.

| Supports it | Cancels it |
|---|---|
| The full sequence happens in order. | Price closes back through the area. |

## Practice

Find two inversions and one overlap. If you cannot, that is fine: write down why.

## Common mistake

“Volume imbalance” does not use volume at all. It is only a candle shape.

## Limits

More types mean more chances to fit the past.

## Evidence, claim by claim

| Claim | Grade |
|---|---|
| The types can be defined by geometry. | **B** · Practitioner framework |
| Special gaps work better than ordinary ones. | **C** · Unverified hypothesis |

## Checkpoint

- [ ] Correctly name four types on 20 examples.
- [ ] I can explain this topic in my own words.

## Sources

- [Huddleston, M. (2022): 2022 ICT Mentorship, Episode 6](https://www.youtube.com/watch?v=Bkt8B3kLATQ)
- [Bailey, D. et al. (2017): The Probability of Backtest Overfitting, Journal of Computational Finance 20(4)](https://escholarship.org/uc/item/4w1110bb)

## Related topics

- [15 Advanced Block Models](../day-03-price-imbalances/15-advanced-block-models.md)
- [24 Advanced ICT Setup Models](../day-05-execution-models/24-advanced-ict-models.md)

## Revision history

| Version | Date | Change |
|---|---|---|
| 0.9.0 | 2026-12-24 | First version |

---

← [12 Fair Value Gap](../day-03-price-imbalances/12-fair-value-gap.md) | [Day 3](README.md) | [14 Order Blocks](../day-03-price-imbalances/14-order-blocks.md) →
