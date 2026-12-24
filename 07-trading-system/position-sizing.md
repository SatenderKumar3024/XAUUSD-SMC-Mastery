# Position sizing

**Size = cash risk ÷ ((stop distance + cost per ounce) × ounces per lot)**, rounded down to your broker’s lot step.

## First, check your broker

| Item | Your broker’s value |
|---|---|
| Ounces per 1.00 lot | ____ |
| Tick size | ____ |
| Smallest lot and lot step | ____ |
| Margin rate for XAUUSD | ____ |
| Account currency | ____ |

There is no universal XAUUSD lot. Do not use the example below until you have replaced its contract size.

## Worked example

Assumptions: $10,000 account, 0.5% risk, entry 3000, stop 2995, cost $0.30 per ounce, 100 ounces per lot, lot step 0.01.

1. Cash risk = 10,000 × 0.005 = **$50**
2. Stop distance = **$5.00**; with cost, $5.30
3. Size = 50 ÷ (5.30 × 100) = 0.0943 lots
4. Rounded down = **0.09 lots**
5. Planned loss = 0.09 × 100 × 5.30 = **$47.70**, inside the $50 limit

If the same broker used 10 ounces per lot, the answer would be 0.94 lots. Same risk, very different lot number.

If the smallest lot risks more than your limit, the answer is no trade.

Use the [sizing template](../08-templates-and-data/position-sizing-template.csv) for practice.
