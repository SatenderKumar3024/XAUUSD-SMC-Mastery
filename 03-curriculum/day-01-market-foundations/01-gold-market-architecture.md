<!-- Generated from curriculum.json by scripts/build-docs.py. Do not edit by hand. -->
# 01 · Gold Market Architecture

> **Where does the gold price come from?** There is no single gold shop for the world. Gold trades in several big markets at once, and your broker shows you a price based on them.

| Topic | Module | Level | Timeframes |
|---|---|---|---|
| 01 of 30 | Day 1: Market Foundations | Beginner | All timeframes; compare venues on H1. |

![Gold Market Architecture: conceptual diagram](../../06-visual-knowledge/svg/topic-01.svg)

## Learning objective

Explain which gold product your chart shows and why prices differ between venues.

## Learn these first

Nothing. Start here.

## Words to know

| Word | Plain meaning |
|---|---|
| **XAUUSD** | The price of one troy ounce of gold in US dollars. |
| **Spot** | Gold priced for near-immediate settlement. |
| **Futures** | A contract to trade gold at a later date. COMEX is the main US market. |
| **CFD** | A deal with your broker on the price. You never own the gold. |
| **OTC** | “Over the counter”: dealers trade directly, not on an exchange. |

## Subtopics

| # | Subtopic | What it means |
|---:|---|---|
| 1.1 | Troy-ounce price quotation | Gold is quoted in US dollars per troy ounce, about 31.1 grams. |
| 1.2 | Loco London OTC market | Dealers trade directly with each other in London; there is no central order book. |
| 1.3 | COMEX gold futures (GC) | The main US futures contract: 100 troy ounces, moving in $0.10 steps ($10 per contract). |
| 1.4 | Shanghai gold markets | Chinese exchanges trade gold in local currency and influence Asian hours. |
| 1.5 | LBMA AM and PM auctions | Benchmark auctions at 10:30 and 15:00 London time. |
| 1.6 | Spot, futures and CFDs | Three different products: near-immediate gold, a dated contract, and a price deal with a broker. |
| 1.7 | Spot–futures basis | The changing gap between futures and spot prices. |
| 1.8 | Exchange for Physical (EFP) | A private swap that links futures positions with physical gold. |
| 1.9 | Broker price feeds | Your chart shows your broker’s own quotes, not a world tape. |
| 1.10 | Physical gold bars | Large bars held in vaults support the wholesale market; most traders never handle them. |
| 1.11 | Institutional participants | Banks, funds, miners, refiners and central banks trade for different reasons. |
| 1.12 | Price formation | The price forms where buyers and sellers in linked markets agree to trade. |

## How it works

Gold trades in linked markets. Arbitrage pulls their prices together, while financing, contract terms and broker mark-ups keep small gaps between them.

## Why it matters for XAUUSD

A level copied from COMEX futures will not match your broker’s XAUUSD chart exactly.

## What to look for on the chart

- Symbol and provider name
- Contract type: spot, CFD or futures
- Quote currency and unit

## Rules to apply

These are starting rules for practice, not optimised settings.

1. Record your broker’s contract size, tick size and hours.
2. Measure the futures–spot gap at the same clock time.
3. Never copy a price level between products without adjusting it.

| Supports it | Cancels it |
|---|---|
| Prices from different venues move together during busy hours. | A gap that stays unexplained by financing or spread: check the feed. |

## Practice

Open XAUUSD and COMEX gold side by side. Write down the price gap at three different times.

## Common mistake

Two brokers can show slightly different gold prices. That is normal, not a trick.

## Limits

London dealer trades are not published trade by trade.

## Evidence, claim by claim

| Claim | Grade |
|---|---|
| Gold trades in several linked venues. | **A** · Established knowledge |
| COMEX GC is 100 oz with a $0.10 tick. | **A** · Established knowledge |
| Futures contribute more to price discovery than their volume suggests. | **A** · Established knowledge |

## Checkpoint

- [ ] Fill in a one-page comparison of spot, CFD and futures without notes.
- [ ] I can explain this topic in my own words.

## Sources

- [CME Group: COMEX gold futures contract specifications](https://www.cmegroup.com/markets/metals/precious/gold.contractSpecs.html)
- [CME Group: Gold futures and options fact card](https://www.cmegroup.com/content/dam/cmegroup/market-regulation/files/gold-futures-and-options-fact-card.pdf)
- [LBMA / ICE Benchmark Administration: LBMA Gold Price](https://www.lbma.org.uk/prices-and-data/lbma-gold-price/lbma-gold-price)
- [World Gold Council: Gold market primer: market size and structure](https://www.gold.org/goldhub/research/market-primer/gold-market-primer-market-size-and-structure)
- [Hauptfleisch, M., Putniņš, T. and Lucey, B. (2016): Who Sets the Price of Gold? London or New York, Journal of Futures Markets 36(6)](https://opus.lib.uts.edu.au/handle/10453/41414)
- [Bank for International Settlements: OTC derivatives statistics at end-June 2025](https://www.bis.org/publ/otc_hy2512.htm)

## Related topics

- [02 Market Microstructure & Order Mechanics](../day-01-market-foundations/02-market-microstructure.md)
- [03 Market Structure & Swing Analysis](../day-01-market-foundations/03-market-structure.md)
- [18 Trading Session Architecture](../day-04-market-context/18-trading-sessions.md)
- [20 Gold Macroeconomics & Intermarket Analysis](../day-04-market-context/20-gold-macroeconomics.md)
- [26 Risk Management & Position Sizing](../day-06-professional-systems/26-risk-management.md)

## Revision history

| Version | Date | Change |
|---|---|---|
| 0.9.1 | 2026-12-24 | Added subtopics: Physical gold bars, Institutional participants, Price formation |
| 0.9.0 | 2026-12-24 | First version |

---

[Day 1](README.md) | [02 Market Microstructure & Order Mechanics](../day-01-market-foundations/02-market-microstructure.md) →
