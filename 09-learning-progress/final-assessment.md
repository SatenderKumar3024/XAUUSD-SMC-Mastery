# Final assessment

Work without notes. Answers are at the bottom; hide them first.

## Part A: Theory (20 questions, 2 marks each)

1. Name three linked markets or products that show a gold price.
2. A long trade closes at which price, bid or ask?
3. What does broker tick volume count?
4. When is a swing high confirmed under a two-candle rule?
5. What is the difference between BOS and CHoCH?
6. Why is SMC “liquidity” on a chart an inference?
7. Name two levels you can mark before a session.
8. Price wicks above a high and closes below it. Which label fits, and what does it not promise?
9. Give the exact condition for a bullish fair value gap.
10. What separates a breaker from a mitigation block in ICT usage?
11. At which candle should an order block be dated in a test?
12. A range runs from 2900 to 3000 and price is 2930. Is that premium or discount, and at what percentage?
13. In India, when is the 08:30 New York release in winter and in summer?
14. Why can real yields affect gold?
15. What must a written bias always include?
16. Name the four steps of the reversal model.
17. Which price triggers the stop on a short trade?
18. What is look-ahead bias?
19. A method wins 40% at 2R and loses 60% at 1R. What is its expectancy before costs?
20. What does a profitable test of 40 trades prove?

## Part B: Sizing (5 problems, 3 marks each)

US-dollar account, 100 ounces per lot, lot step 0.01, cost $0.30 per ounce. Round down.

| # | Equity | Risk | Stop distance |
|---:|---:|---:|---:|
| 1 | $10,000 | 0.5% | $10 |
| 2 | $10,000 | 1.0% | $20 |
| 3 | $5,000 | 0.5% | $8 |
| 4 | $25,000 | 0.5% | $15 |
| 5 | $1,000 | 0.5% | $10 |

<details>
<summary>Show answers</summary>

### Part A

1. Any three: London OTC spot, COMEX futures, Shanghai markets, retail CFDs.
2. The bid.
3. Price updates in the broker’s feed, not ounces traded.
4. After the second candle to its right closes.
5. BOS closes past a level with the trend. CHoCH is the first close against it past the protected swing.
6. Candles do not show resting orders.
7. Examples: previous-day high and low, previous-week high and low, equal highs, a completed session’s extremes.
8. A sweep, if it meets your window rule. It does not promise a reversal.
9. Candle 3’s low is above candle 1’s high.
10. A breaker follows a sweep; a mitigation block does not.
11. The candle that confirms the structure break.
12. Discount, at 30%.
13. 19:00 IST in winter and 18:00 IST in summer.
14. Gold pays no interest, so higher real yields raise the cost of holding it. The link is not fixed.
15. A cancelling price.
16. Sweep, shift, pullback, plan.
17. The ask.
18. Using information that was not known at the time.
19. +0.2R per trade.
20. Nothing about a lasting edge. It is a pilot.

### Part B

| # | Cash risk | Calculation | Answer | Planned loss |
|---:|---:|---|---:|---:|
| 1 | $50 | 50 ÷ (10.30 × 100) = 0.0485 | 0.04 lots | $41.20 |
| 2 | $100 | 100 ÷ (20.30 × 100) = 0.0493 | 0.04 lots | $81.20 |
| 3 | $25 | 25 ÷ (8.30 × 100) = 0.0301 | 0.03 lots | $24.90 |
| 4 | $125 | 125 ÷ (15.30 × 100) = 0.0817 | 0.08 lots | $122.40 |
| 5 | $5 | 5 ÷ (10.30 × 100) = 0.0049 | No trade | The smallest lot would risk $10.30 |

</details>
