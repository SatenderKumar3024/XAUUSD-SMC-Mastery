<!-- Generated from curriculum.json by scripts/build-docs.py. Do not edit by hand. -->
# 26 · Risk Management & Position Sizing

> **How much should I trade?** Decide how much money you can lose first. Then let the stop distance decide the size. Never do it the other way round.

| Topic | Module | Level | Timeframes |
|---|---|---|---|
| 26 of 30 | Day 6: Risk, Validation and Performance | Intermediate | Every timeframe. |

![Risk Management & Position Sizing: conceptual diagram](../../06-visual-knowledge/svg/topic-26.svg)

## Learning objective

Calculate size from risk, using your broker’s numbers.

## Learn these first

[01 Gold Market Architecture](../day-01-market-foundations/01-gold-market-architecture.md) · [02 Market Microstructure & Order Mechanics](../day-01-market-foundations/02-market-microstructure.md) · [25 Trade Execution Architecture](../day-05-execution-models/25-trade-execution.md)

## Words to know

| Word | Plain meaning |
|---|---|
| **Risk per trade** | The most you accept losing on one trade. |
| **Lot** | Your broker’s trading unit. Check how many ounces it holds. |
| **Leverage** | Borrowed size. It makes losses bigger too. |
| **Margin** | The deposit your broker holds while a trade is open. |
| **Drawdown** | How far your account has fallen from its highest point. |

## Subtopics

| # | Subtopic | What it means |
|---:|---|---|
| 26.1 | Contract specifications | Ounces per lot, tick size and limits, from your broker. |
| 26.2 | Tick size and value | The smallest move and what it is worth. |
| 26.3 | Risk per trade | A small fixed share of the account. |
| 26.4 | Stop distance in dollars | Entry price minus stop price. |
| 26.5 | Position-size formula | Cash risk divided by stop distance times contract size. |
| 26.6 | Leverage and margin | Borrowed size and the deposit it needs. |
| 26.7 | Notional exposure | The full value of the gold you control. |
| 26.8 | Swap and financing cost | The daily cost of holding overnight. |
| 26.9 | Correlated exposure | Several trades that are really one bet. |
| 26.10 | Daily and weekly loss limits | Hard limits that end your day or week. |
| 26.11 | Drawdown and risk of ruin | How deep losses go, and the chance of not recovering. |
| 26.12 | Planned risk-to-reward | Compare the planned loss with the planned gain before entry. |

## How it works

Loss = size × contract size × stop distance. Fix the loss first and solve for size.

## Why it matters for XAUUSD

Contract sizes for XAUUSD differ, so a copied lot size can be badly wrong.

## What to look for on the chart

- Ounces per lot
- Smallest lot step
- Account currency

## Rules to apply

These are starting rules for practice, not optimised settings.

1. Size = cash risk ÷ ((stop distance + costs) × contract size).
2. Round down to the lot step.
3. If the smallest lot risks too much, do not trade.

| Supports it | Cancels it |
|---|---|
| The recalculated loss is within your limit. | Unverified contract details. |

## Practice

Find your broker’s contract size. Then work out the lot size for $5, $10 and $20 stops.

## Common mistake

Do not copy lot sizes from the internet. Contract size differs between brokers.

## Limits

Gaps and slippage can make the loss larger than planned.

## Evidence, claim by claim

| Claim | Grade |
|---|---|
| The formula is arithmetic. | **A** · Established knowledge |
| 0.5% is the best risk level. | **C** · Unverified hypothesis |

## Checkpoint

- [ ] 20 sizing problems with 100% correct.
- [ ] I can explain this topic in my own words.

## Sources

- [CME Group: COMEX gold futures contract specifications](https://www.cmegroup.com/markets/metals/precious/gold.contractSpecs.html)
- [CME Group: Gold futures and options fact card](https://www.cmegroup.com/content/dam/cmegroup/market-regulation/files/gold-futures-and-options-fact-card.pdf)

## Related topics

- [27 Trade Management & Exit Optimization](../day-06-professional-systems/27-trade-management.md)
- [28 Quantitative Backtesting & Validation](../day-06-professional-systems/28-quantitative-validation.md)
- [29 Trading Performance & Psychology](../day-06-professional-systems/29-performance-psychology.md)

## Revision history

| Version | Date | Change |
|---|---|---|
| 0.9.1 | 2026-12-24 | Added subtopics: Planned risk-to-reward |
| 0.9.0 | 2026-12-24 | First version |

---

← [25 Trade Execution Architecture](../day-05-execution-models/25-trade-execution.md) | [Day 6](README.md) | [27 Trade Management & Exit Optimization](../day-06-professional-systems/27-trade-management.md) →
