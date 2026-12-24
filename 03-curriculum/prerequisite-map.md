<!-- Generated from curriculum.json by scripts/build-docs.py. Do not edit by hand. -->
# Prerequisite map

Arrows show the closest prerequisites only. The [topic index](master-topic-index.md) lists them all.

```mermaid
flowchart LR
  subgraph M1["Day 1: Market Foundations"]
    T1["01 Gold Market Architecture"]
    T2["02 Market Microstructure and Order Mechanics"]
    T3["03 Market Structure and Swing Analysis"]
    T4["04 Internal and External Structural Hierarchy"]
    T5["05 Structural Transitions: BOS, CHoCH and MSS"]
  end
  subgraph M2["Day 2: Liquidity Architecture"]
    T6["06 Buy-Side and Sell-Side Liquidity"]
    T7["07 Liquidity Pool Mapping"]
    T8["08 Internal and External Range Liquidity"]
    T9["09 Liquidity Sweeps and Runs"]
    T10["10 Inducement and Failed-Move Traps"]
  end
  subgraph M3["Day 3: Price Zones and Imbalances"]
    T11["11 Displacement and Impulsive Price Delivery"]
    T12["12 Fair Value Gap"]
    T13["13 Advanced Imbalance Models"]
    T14["14 Order Blocks"]
    T15["15 Advanced Block Models"]
  end
  subgraph M4["Day 4: Market Context and Price Delivery"]
    T16["16 Dealing Range and Relative Valuation"]
    T17["17 Multi-Timeframe Analysis"]
    T18["18 Trading Session Architecture"]
    T19["19 Power of Three and Price-Delivery Cycles"]
    T20["20 Gold Macroeconomics and Intermarket Analysis"]
  end
  subgraph M5["Day 5: Advanced Execution Models"]
    T21["21 Directional Bias Framework"]
    T22["22 SMC Reversal Model"]
    T23["23 SMC Continuation Model"]
    T24["24 Advanced ICT Setup Models"]
    T25["25 Trade Execution Architecture"]
  end
  subgraph M6["Day 6: Risk, Validation and Performance"]
    T26["26 Risk Management and Position Sizing"]
    T27["27 Trade Management and Exit Optimization"]
    T28["28 Quantitative Backtesting and Validation"]
    T29["29 Trading Performance and Psychology"]
    T30["30 Complete XAUUSD SMC Trading System"]
  end
  T1 --> T2
  T2 --> T3
  T3 --> T4
  T4 --> T5
  T5 --> T6
  T6 --> T7
  T7 --> T8
  T8 --> T9
  T9 --> T10
  T5 --> T11
  T11 --> T12
  T12 --> T13
  T9 --> T14
  T12 --> T14
  T13 --> T15
  T14 --> T15
  T14 --> T16
  T16 --> T17
  T7 --> T18
  T16 --> T19
  T18 --> T19
  T18 --> T20
  T17 --> T21
  T19 --> T21
  T20 --> T21
  T21 --> T22
  T21 --> T23
  T15 --> T24
  T22 --> T24
  T23 --> T24
  T24 --> T25
  T25 --> T26
  T26 --> T27
  T27 --> T28
  T28 --> T29
  T10 --> T30
  T29 --> T30
```
