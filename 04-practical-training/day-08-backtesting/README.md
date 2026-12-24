# Day 8: Backtesting

**Goal:** learn an honest test by running a small one.

## Prepare

- One setup from the [setup models](../../07-trading-system/setup-models.md)
- Price history that states its time zone and whether prices are bid, ask or mid
- The [backtesting template](../../08-templates-and-data/backtesting-template.csv)

## Six-hour plan

| Time | Work |
|---|---|
| 0:00–1:00 | Write the rule and freeze it with today’s date |
| 1:00–1:30 | Check the data: gaps, duplicates, clock changes |
| 1:30–4:30 | Record 30–50 setups in date order, losses and missed fills included |
| 4:30–5:15 | Calculate the results below |
| 5:15–6:00 | Write the one-page report |

## Rules of the test

1. Date each signal at the candle that completes it. In [one public case](https://github.com/GifariKemal/xaubot-ai/issues/4), dating order blocks too early lifted the reported win rate from about 35% to 63.9%.
2. Take off spread, commission, slippage and overnight cost.
3. If one candle hits both stop and target, count a loss.
4. Set the newest 20% of dates aside. Do not look at them today.
5. Compare with random entries that use the same side, stop and target.

## Calculate

| Measure | Formula |
|---|---|
| Expectancy | sum of net R ÷ number of trades |
| Profit factor | sum of winning R ÷ sum of losing R |
| Maximum drawdown | largest fall in the running total of R |
| Rough 95% range | average ± 1.96 × standard deviation ÷ √trades |

## Report

- [ ] Rule and version
- [ ] Data source, dates and price side
- [ ] Costs used
- [ ] Results with the rough range
- [ ] Comparison with random entries
- [ ] One of: `REJECTED`, `REVISE` or `CONTINUE`

A sample of 30–50 teaches the process. It cannot prove an edge, and its range will usually include zero.
