# Templates and data

| File | Use it for |
|---|---|
| [trading-journal.csv](trading-journal.csv) | Every simulated trade |
| [backtesting-template.csv](backtesting-template.csv) | One row per historical setup, including losses and missed fills |
| [forward-testing-template.csv](forward-testing-template.csv) | Demo decisions made in real time, including “no trade” |
| [position-sizing-template.csv](position-sizing-template.csv) | Size from risk; the formulas work in Excel, Sheets and LibreOffice |
| [chart-annotation-template.md](chart-annotation-template.md) | Marking one chart |
| [weekly-review-template.md](weekly-review-template.md) | Reviewing one week |

## Keep records honest

Fill in `record_type` on every row: `BACKTEST`, `REPLAY`, `DEMO` or `LIVE`. Never mix them in one result.

The three record files are empty on purpose. No results have been invented. The sizing file has one labelled example row, and its prices and contract size are not your broker’s.

## Column notes

- **r_multiple**: net result divided by planned cash risk.
- **mae_r / mfe_r**: the worst and best points reached, measured in R.
- **confirmation_time_utc**: when the last condition became known. It must not be later than the entry.
- **sample_in_or_out**: `IN` for data used to build the rule, `OUT` for untouched data.
- **validation_class**: `PILOT`, `REJECTED`, `REVISE` or `CONTINUE`.
