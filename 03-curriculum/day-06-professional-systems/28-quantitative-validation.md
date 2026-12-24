<!-- Generated from curriculum.json by scripts/build-docs.py. Do not edit by hand. -->
# 28 · Quantitative Backtesting & Validation

> **How do I know if my method really works?** Write exact rules and test them on old data. Then test again on data you have never touched, with all costs included.

| Topic | Module | Level | Timeframes |
|---|---|---|---|
| 28 of 30 | Day 6: Risk, Validation and Performance | Professional | The timeframe you plan to trade. |

![Quantitative Backtesting & Validation: conceptual diagram](../../06-visual-knowledge/svg/topic-28.svg)

## Learning objective

Test a rule honestly enough to reject it.

## Learn these first

[21 Directional Bias Framework](../day-05-execution-models/21-directional-bias.md) · [22 SMC Reversal Model](../day-05-execution-models/22-reversal-model.md) · [23 SMC Continuation Model](../day-05-execution-models/23-continuation-model.md) · [24 Advanced ICT Setup Models](../day-05-execution-models/24-advanced-ict-models.md) · [25 Trade Execution Architecture](../day-05-execution-models/25-trade-execution.md) · [26 Risk Management & Position Sizing](../day-06-professional-systems/26-risk-management.md) · [27 Trade Management & Exit Optimization](../day-06-professional-systems/27-trade-management.md)

## Words to know

| Word | Plain meaning |
|---|---|
| **Backtest** | Trying your rules on past prices. |
| **Look-ahead bias** | Accidentally using information from the future. |
| **Overfitting** | Rules that fit the past perfectly and then fail. |
| **Out-of-sample** | Fresh data kept aside for a final, honest test. |
| **Expectancy** | Your average result per trade. |

## Subtopics

| # | Subtopic | What it means |
|---:|---|---|
| 28.1 | Testable hypothesis | A claim that data could prove wrong. |
| 28.2 | Historical data quality | Check gaps, times and price source. |
| 28.3 | Objective signal rules | Rules a stranger could follow. |
| 28.4 | Look-ahead bias | Using information not known at the time. |
| 28.5 | Overfitting and data mining | Trying many versions until one looks good. |
| 28.6 | Transaction-cost model | Spread, commission, slippage and swap. |
| 28.7 | Random-entry baseline | Same trades at random times, for comparison. |
| 28.8 | Out-of-sample testing | Data kept untouched until the end. |
| 28.9 | Walk-forward analysis | Repeated tests moving forward in time. |
| 28.10 | Expectancy and profit factor | Average result per trade, and total wins over total losses. |
| 28.11 | Regime robustness | Results split by trend, range and volatility. |
| 28.12 | Sample size | Few trades give a wide range of possible true results. |
| 28.13 | Forward simulation | Follow frozen rules on new prices, without real money. |

## How it works

A test asks whether results beat luck, costs and a simple alternative.

## Why it matters for XAUUSD

Gold’s long rise can make almost any buying rule look clever.

## What to look for on the chart

- Exact written rules
- Costs included
- Data never used before

## Rules to apply

These are starting rules for practice, not optimised settings.

1. Mark signals at the candle that confirms them.
2. Keep the newest data for one final test.
3. Compare with random entries using the same stop and target.

| Supports it | Cancels it |
|---|---|
| Results survive costs, the baseline and unseen data. | Any use of future information. |

## Practice

Write one setup as yes-or-no rules. Ask a friend to apply them. Did you both get the same trades?

## Common mistake

Thirty good trades can be luck. A small test tells you what to study next, not that you are ready.

## Limits

30–50 examples teach the process; they prove nothing about an edge.

## Evidence, claim by claim

| Claim | Grade |
|---|---|
| Trying many versions inflates results. | **A** · Established knowledge |
| One case fell from a 63.9% to about a 35% win rate after a look-ahead fix. | **B** · Practitioner framework |
| A profitable backtest will continue. | **C** · Unverified hypothesis |

## Checkpoint

- [ ] A report another person can repeat from your notes.
- [ ] I can explain this topic in my own words.

## Sources

- [Bailey, D. et al. (2017): The Probability of Backtest Overfitting, Journal of Computational Finance 20(4)](https://escholarship.org/uc/item/4w1110bb)
- [Bailey, D. and López de Prado, M. (2014): The Deflated Sharpe Ratio](https://papers.ssrn.com/abstract=2460551)
- [Babayans, K. (2026): Is There Timing in Smart Money? (working paper)](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7608245)
- [AaroNLaU0307 (GitHub): Multi-instrument SMC backtest study (code repository)](https://github.com/AaroNLaU0307/quant-backtest-framework)
- [GifariKemal: Look-ahead leak in an order-block backtest (issue 4)](https://github.com/GifariKemal/xaubot-ai/issues/4)

## Related topics

- [29 Trading Performance & Psychology](../day-06-professional-systems/29-performance-psychology.md)

## Revision history

| Version | Date | Change |
|---|---|---|
| 0.9.1 | 2026-12-24 | Added subtopics: Sample size, Forward simulation |
| 0.9.0 | 2026-12-24 | First version |

---

← [27 Trade Management & Exit Optimization](../day-06-professional-systems/27-trade-management.md) | [Day 6](README.md) | [29 Trading Performance & Psychology](../day-06-professional-systems/29-performance-psychology.md) →
