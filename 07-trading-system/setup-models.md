# Setup models

Two baseline models, written so they can be tested. Neither is proven. One [2026 working paper](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7608245) found no measurable benefit from rule-based SMC entry timing on gold.

| Step | Reversal | Continuation |
|---|---|---|
| Context | A level marked before the session | A clear H4 trend |
| Event | Sweep: past the level, then a close back within three candles | BOS: a close past the last swing with the trend |
| Strength | Opposite displacement: body at least 1.5 times the recent median and 70% of the candle | The breaking candle meets the same rule |
| Shift or hold | A close through the protected swing (MSS) | The protected swing holds during the pullback |
| Entry | First return to the new gap or block | First return to a gap or block in the trend’s direction |
| Stop | Beyond the sweep’s far point plus spread | Beyond the pullback’s far point plus spread |
| Target | Nearest opposite level | Next outside level |
| Cancel | The far point trades again, news is due, or ____ candles pass | The protected swing closes broken, news is due, or ____ candles pass |

## Fixed definitions

- A swing needs two candles on each side and is known only after the second right-hand candle closes.
- A signal is dated at the candle that completes it.
- If one candle touches both stop and target, count it as a loss unless smaller data proves otherwise.

Learn the parts: [reversal](../03-curriculum/day-05-execution-models/22-reversal-model.md), [continuation](../03-curriculum/day-05-execution-models/23-continuation-model.md), [testing](../03-curriculum/day-06-professional-systems/28-quantitative-validation.md).
