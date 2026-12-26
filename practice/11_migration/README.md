# 11 · Compare two versions of a payment model

The old model returns 125. Its replacement returns two strings, `"0.9875"` and `"0.0125"`. A dashboard calls this a large disagreement. Both models may actually mean a 1.25% chance of fraud.

Build `compare` for a trial rollout. Only the live result reaches the payment system. The shadow model runs alongside it to collect comparisons. Ask how to identify the fraud class, which units the dashboard expects and what to return if only one model responds.

Open [client.py](client.py) for the supplied types and model behavior. Work in [adapter.py](adapter.py) and [test_adapter.py](test_adapter.py). Run `python3 -m unittest -v` from this directory.

<details>
<summary>Interviewer answers · open after asking your questions</summary>

Either client can serve either schema during a rollout. Call the live client first, once. Only after a valid live result should you call the shadow client once.

| Response | Meaning |
|---|---|
| `LegacyScore(125)` | Fraud risk in whole basis points, from 0 to 10,000 inclusive. |
| `ClassScores(("legit", "fraud"), ("0.9875", "0.0125"))` | Each label goes with the string at its position. The order can change. |

One basis point is 0.01 percentage points. In the new format require exactly one `fraud` and one `legit` label, with exactly two finite decimal probabilities in [0, 1] that sum to one before rounding. A valid string must parse as a finite Python `Decimal`. Convert fraud probability to whole basis points, rounding half up once. For example, 0.01255 becomes 126. Decimal strings have at most ten fractional digits.

Return `Comparison(live_bps, shadow_bps, status)`. Use `"same"` when the converted integers match and `"different"` otherwise.

An invalid live response raises `ValueError`. Propagate a live timeout. For an invalid shadow response or shadow timeout preserve the live result, set `shadow_bps` to `None` and use `"invalid"` or `"offline"` respectively. Let unrelated errors propagate.

Add tests that reverse the classes and put a malformed response first on the live side and then on the shadow side. Include an exact half-basis-point case.

</details>

<details>
<summary>Change request · open after the first version works</summary>

The replacement model now also supports three labels, `legit`, `stolen_card` and `account_takeover`, once each in any order. Both stolen cards and account takeovers count as fraud. Combine their probabilities before rounding. Keep the original formats working. Test two fraud classes of 0.00004 each with the remaining 0.99992 assigned to legit.

</details>

### Discuss

If 2% of requests disagree but the new model times out on another 15%, what would you put on a rollout dashboard?

<details>
<summary>Reviewer guide · open after the exercise</summary>

Run the tests and try new inputs. Award each row only when all its checks pass. For a baseline review, omit the fifth row (85 possible points). If the discussion is unavailable, subtract 10 more from the maximum.

| Points | What to check |
|---:|---|
| 25 | Both clients accept either schema. Label order does not change the meaning. |
| 20 | Validation catches missing, repeated and unexpected classes, invalid totals and nonfinite values. |
| 15 | An unusable live result prevents a shadow call. A shadow problem preserves live risk. |
| 15 | Tests cover half-up rounding and distinguish unavailable from invalid responses. |
| 15 | The three-class format combines both fraud classes before rounding and retains old formats. |
| 10 | The answer to the discussion question uses a concrete example and explains its impact. |

</details>
