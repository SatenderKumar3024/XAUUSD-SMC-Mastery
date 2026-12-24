<!-- Generated from curriculum.json by scripts/build-docs.py. Do not edit by hand. -->
# 25 · Trade Execution Architecture

> **How do I turn an idea into an order?** Write five things before you press anything: entry, stop, target, size and when you will cancel.

| Topic | Module | Level | Timeframes |
|---|---|---|---|
| 25 of 30 | Day 5: Advanced Execution Models | Advanced | M15, M5 and M1. |

![Trade Execution Architecture: conceptual diagram](../../06-visual-knowledge/svg/topic-25.svg)

## Learning objective

Turn a setup into a complete practice order.

## Learn these first

[02 Market Microstructure & Order Mechanics](../day-01-market-foundations/02-market-microstructure.md) · [18 Trading Session Architecture](../day-04-market-context/18-trading-sessions.md) · [20 Gold Macroeconomics & Intermarket Analysis](../day-04-market-context/20-gold-macroeconomics.md) · [21 Directional Bias Framework](../day-05-execution-models/21-directional-bias.md) · [22 SMC Reversal Model](../day-05-execution-models/22-reversal-model.md) · [23 SMC Continuation Model](../day-05-execution-models/23-continuation-model.md) · [24 Advanced ICT Setup Models](../day-05-execution-models/24-advanced-ict-models.md)

## Words to know

| Word | Plain meaning |
|---|---|
| **Entry** | The price where you want to get in. |
| **Stop** | The price where you get out if you are wrong. |
| **Target** | The price where you plan to take profit. |
| **Slippage** | You are filled at a worse price than you expected. |
| **Reward-to-risk** | How much you could make for each $1 you risk. |

## Subtopics

| # | Subtopic | What it means |
|---:|---|---|
| 25.1 | Setup qualification list | Every box ticked before an order. |
| 25.2 | Limit or confirmation entry | Enter at a price, or wait for proof. |
| 25.3 | Order-type selection | Match the order to the plan. |
| 25.4 | Bid–ask trigger side | Sell stops use the bid; buy stops, including stops on shorts, use the ask. |
| 25.5 | Volatility-buffered stop | Add space for normal noise. |
| 25.6 | Spread and slippage limits | The most cost you will accept. |
| 25.7 | Minimum reward-to-risk | The least reward you accept for the risk. |
| 25.8 | Pending-order expiry | When an unfilled order is cancelled. |
| 25.9 | News stand-down window | No new trades around major releases. |
| 25.10 | No-trade conditions | A written list of times to stay out. |

## How it works

The plan meets real costs here: spread, slippage and missed fills.

## Why it matters for XAUUSD

Stops on short gold trades are triggered by the ask, which a bid chart does not show.

## What to look for on the chart

- Entry, stop and target
- Current spread
- Time to the next release

## Rules to apply

These are starting rules for practice, not optimised settings.

1. No order with an empty box.
2. Add the spread to stops on short trades.
3. Cancel unfilled orders at the written time.

| Supports it | Cancels it |
|---|---|
| The practice fill is within your cost limit. | Any missing field or a spread above the limit. |

## Practice

Fill in ten practice tickets on a demo account. If one box is empty, do not place the trade.

## Common mistake

A stop does not guarantee your exit price. In fast markets, the loss can be larger.

## Limits

Demo fills are often better than real ones.

## Evidence, claim by claim

| Claim | Grade |
|---|---|
| A stop order does not guarantee its price. | **A** · Established knowledge |
| Buy orders fill at the ask. | **A** · Established knowledge |
| Confirmation entries are better than limit entries. | **C** · Unverified hypothesis |

## Checkpoint

- [ ] Complete 20 tickets with every field filled in.
- [ ] I can explain this topic in my own words.

## Sources

- [CME Group: COMEX gold futures contract specifications](https://www.cmegroup.com/markets/metals/precious/gold.contractSpecs.html)
- [Babayans, K. (2026): Is There Timing in Smart Money? (working paper)](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7608245)

## Related topics

- [26 Risk Management & Position Sizing](../day-06-professional-systems/26-risk-management.md)
- [28 Quantitative Backtesting & Validation](../day-06-professional-systems/28-quantitative-validation.md)

## Revision history

| Version | Date | Change |
|---|---|---|
| 0.9.0 | 2026-12-24 | First version |

---

← [24 Advanced ICT Setup Models](../day-05-execution-models/24-advanced-ict-models.md) | [Day 5](README.md) | [26 Risk Management & Position Sizing](../day-06-professional-systems/26-risk-management.md) →
