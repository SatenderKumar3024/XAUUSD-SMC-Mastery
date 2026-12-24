<!-- Generated from curriculum.json by scripts/build-docs.py. Do not edit by hand. -->
# 18 · Trading Session Architecture

> **What time of day does gold move most?** Activity usually builds when London opens and is often busiest when London and New York overlap. In India, that is the evening.

| Topic | Module | Level | Timeframes |
|---|---|---|---|
| 18 of 30 | Day 4: Market Context and Price Delivery | Intermediate | H1, M15 and M5. |

![Trading Session Architecture: conceptual diagram](../../06-visual-knowledge/svg/topic-18.svg)

## Learning objective

Convert session times correctly all year.

## Learn these first

[01 Gold Market Architecture](../day-01-market-foundations/01-gold-market-architecture.md) · [02 Market Microstructure & Order Mechanics](../day-01-market-foundations/02-market-microstructure.md) · [07 Liquidity Pool Mapping](../day-02-liquidity-intelligence/07-liquidity-pool-mapping.md)

## Words to know

| Word | Plain meaning |
|---|---|
| **Session** | The working hours of one trading region. |
| **Overlap** | When London and New York are both open. |
| **IST** | India Standard Time. It never changes for summer. |
| **Daylight saving** | UK and US clocks move, so your IST times shift by an hour. |
| **Rollover** | The end of the trading day, when spreads often widen. |

## Subtopics

| # | Subtopic | What it means |
|---:|---|---|
| 18.1 | Asian session | Often quieter; it sets an early range. |
| 18.2 | London session | Activity rises as Europe opens. |
| 18.3 | New York session | US data and COMEX trading add activity. |
| 18.4 | London–New York overlap | Both centres are open together. |
| 18.5 | Opening ranges | The first range after a session opens. |
| 18.6 | ICT kill zones | ICT’s preferred hours; sources disagree on exact times. |
| 18.7 | Benchmark auctions | 10:30 and 15:00 London time. |
| 18.8 | COMEX daily break | COMEX pauses for 60 minutes from 17:00 New York time. |
| 18.9 | Rollover spread widening | Broker spreads often widen around the daily rollover. |
| 18.10 | Holiday liquidity | Thin trading on UK, US and Asian holidays. |
| 18.11 | DST calendar changes | UK and US clocks change on different dates. |
| 18.12 | IST time conversion | India stays at UTC+5:30 all year. |
| 18.13 | Session proxies | Session boxes are simple stand-ins; gold trades without one central opening bell. |

## How it works

Activity follows working hours, benchmark auctions and data releases in each region.

## Why it matters for XAUUSD

For a learner in India, the London–New York overlap falls in the evening.

## What to look for on the chart

- Local opening times
- Summer or winter clocks
- Auction and data times

## Rules to apply

These are starting rules for practice, not optimised settings.

1. Store times in the local zone, then convert.
2. Recheck in March, October and November.
3. Mark the COMEX pause and stay out around it.

| Supports it | Cancels it |
|---|---|
| Your times match the official local schedule. | A fixed India time used all year. |

## Practice

Write tonight’s London, New York and overlap times in IST and set alarms.

## Common mistake

Do not memorise one set of times for the whole year. Check them in March, October and November.

## Limits

Session boxes are conventions; gold has no single opening bell.

## Evidence, claim by claim

| Claim | Grade |
|---|---|
| LBMA auctions run at 10:30 and 15:00 London. | **A** · Established knowledge |
| COMEX pauses for an hour from 17:00 New York. | **A** · Established knowledge |
| Kill zones give better trades. | **C** · Unverified hypothesis |

## Checkpoint

- [ ] Convert ten times correctly, including changeover weeks.
- [ ] I can explain this topic in my own words.

## Sources

- [LBMA / ICE Benchmark Administration: LBMA Gold Price](https://www.lbma.org.uk/prices-and-data/lbma-gold-price/lbma-gold-price)
- [CME Group: Gold futures and options fact card](https://www.cmegroup.com/content/dam/cmegroup/market-regulation/files/gold-futures-and-options-fact-card.pdf)
- [Federal Reserve: FOMC meeting calendars](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm)
- [LuxAlgo: Silver Bullet concept page](https://www.luxalgo.com/library/concept/silver-bullet/)
- [US Bureau of Labor Statistics: Release schedule 2027](https://www.bls.gov/schedule/2027/home.htm)

## Related topics

- [19 Power of Three & Price-Delivery Cycles](../day-04-market-context/19-power-of-three.md)
- [20 Gold Macroeconomics & Intermarket Analysis](../day-04-market-context/20-gold-macroeconomics.md)
- [21 Directional Bias Framework](../day-05-execution-models/21-directional-bias.md)
- [25 Trade Execution Architecture](../day-05-execution-models/25-trade-execution.md)

## Revision history

| Version | Date | Change |
|---|---|---|
| 0.9.1 | 2026-12-24 | Added subtopics: Session proxies |
| 0.9.0 | 2026-12-24 | First version |

---

← [17 Multi-Timeframe Analysis](../day-04-market-context/17-multi-timeframe-analysis.md) | [Day 4](README.md) | [19 Power of Three & Price-Delivery Cycles](../day-04-market-context/19-power-of-three.md) →
