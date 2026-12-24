<!-- Generated from curriculum.json by scripts/build-docs.py. Do not edit by hand. -->
# 02 · Market Microstructure & Order Mechanics

> **What actually makes the price move?** Price moves when eager buyers or sellers use up the orders waiting at the current price. It then has to jump to the next price.

| Topic | Module | Level | Timeframes |
|---|---|---|---|
| 02 of 30 | Day 1: Market Foundations | Beginner | Ticks, M1 and M5. |

![Market Microstructure & Order Mechanics: conceptual diagram](../../06-visual-knowledge/svg/topic-02.svg)

## Learning objective

Describe how orders meet and why spreads and slippage exist.

## Learn these first

[01 Gold Market Architecture](../day-01-market-foundations/01-gold-market-architecture.md)

## Words to know

| Word | Plain meaning |
|---|---|
| **Bid** | The price you get when you sell. |
| **Ask** | The price you pay when you buy. |
| **Spread** | The gap between bid and ask. It is a cost to you. |
| **Market order** | “Do it now.” You accept the available price. |
| **Limit order** | “Only at my price or better.” It may never fill. |

## Subtopics

| # | Subtopic | What it means |
|---:|---|---|
| 2.1 | Bid, ask and midpoint | Sell at the bid, buy at the ask; the midpoint is halfway between. |
| 2.2 | Market and limit orders | Market orders take the price now; limit orders wait for a price. |
| 2.3 | Stop and stop-limit orders | Stops become market orders when touched; stop-limits add a price limit. |
| 2.4 | Order book and matching | Exchanges match buyers and sellers by price and time. |
| 2.5 | Depth and resiliency | How much is waiting, and how fast it refills after a big trade. |
| 2.6 | Price impact | Large orders move price as they use up waiting orders. |
| 2.7 | Tick volume vs real volume | Broker tick volume counts price updates, not ounces traded. |
| 2.8 | Open interest and COT data | Open contracts, and a weekly US report on who holds them. |
| 2.9 | What candles cannot show | Candles hide who traded, how much and why. |
| 2.10 | Slippage | The gap between the price you expected and the price you got. |

## How it works

An eager order uses up waiting orders. If too few are waiting, price moves to the next level to find more.

## Why it matters for XAUUSD

Thin periods and news releases can widen gold spreads and turn a good-looking entry into a poor one.

## What to look for on the chart

- Current bid and ask
- Spread compared with its normal value
- Time of day and scheduled news

## Rules to apply

These are starting rules for practice, not optimised settings.

1. Log the spread before every simulated entry.
2. Skip entries when the spread exceeds your written limit.
3. Treat tick volume as activity, not as size.

| Supports it | Cancels it |
|---|---|
| Your logged spread and fills match your cost assumptions. | Any conclusion about who traded that rests on candles alone. |

## Practice

Note your broker’s spread at a quiet hour, a busy hour and just after a news release.

## Common mistake

A candle shows where price went. It does not show who traded or why.

## Limits

Retail charts show one broker’s quotes only.

## Evidence, claim by claim

| Claim | Grade |
|---|---|
| Market orders consume resting orders. | **A** · Established knowledge |
| CFTC position data are for Tuesday and usually released on Friday. | **A** · Established knowledge |
| A candle pattern identifies a bank’s order. | **C** · Unverified hypothesis |

## Checkpoint

- [ ] Correctly explain ten order situations, including a stop that slips.
- [ ] I can explain this topic in my own words.

## Sources

- [CME Group: COMEX gold futures contract specifications](https://www.cmegroup.com/markets/metals/precious/gold.contractSpecs.html)
- [CFTC: Disaggregated Commitments of Traders, explanatory notes](https://www.cftc.gov/MarketReports/CommitmentsofTraders/DisaggregatedExplanatoryNotes/index.htm)
- [Hauptfleisch, M., Putniņš, T. and Lucey, B. (2016): Who Sets the Price of Gold? London or New York, Journal of Futures Markets 36(6)](https://opus.lib.uts.edu.au/handle/10453/41414)

## Related topics

- [03 Market Structure & Swing Analysis](../day-01-market-foundations/03-market-structure.md)
- [06 Buy-Side & Sell-Side Liquidity](../day-02-liquidity-intelligence/06-buy-side-sell-side-liquidity.md)
- [11 Displacement & Impulsive Price Delivery](../day-03-price-imbalances/11-displacement.md)
- [18 Trading Session Architecture](../day-04-market-context/18-trading-sessions.md)
- [20 Gold Macroeconomics & Intermarket Analysis](../day-04-market-context/20-gold-macroeconomics.md)
- [25 Trade Execution Architecture](../day-05-execution-models/25-trade-execution.md)

## Revision history

| Version | Date | Change |
|---|---|---|
| 0.9.1 | 2026-12-24 | Added subtopics: Slippage |
| 0.9.0 | 2026-12-24 | First version |

---

← [01 Gold Market Architecture](../day-01-market-foundations/01-gold-market-architecture.md) | [Day 1](README.md) | [03 Market Structure & Swing Analysis](../day-01-market-foundations/03-market-structure.md) →
