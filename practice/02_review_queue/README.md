# 02 · Fraud review queue

An investigator has time to check one more transfer. A \$10 transfer has a 50% chance of fraud. A \$50 transfer has a 20% chance. Which one should the investigator check first?

Write `decide` to return the IDs of the transfers worth investigating, in the order the team should review them.

## Before you code · 0–8 minutes

How much money can an investigation recover? What does it cost? Must the team use every available slot? Try answering aloud before opening the rules.

Read [client.py](client.py) and implement `decide` in [policy.py](policy.py). Keep the supplied data classes and leave the inputs unchanged. Everything runs offline with Python 3.10+ and the standard library.

<details>
<summary>What the interviewer tells you · 8–35 minutes</summary>

`decide(items: list[Transfer], k: int, client: ModelClient) -> tuple[str, ...]`

The team can review at most `k` transfers. If `k` is zero, return `()` without calling the model. Each transfer has a unique ID and a positive amount in cents. Skip transfers marked `recovered=True` because the money is already back.

For each remaining transfer, call `client.predict(transfer)` once in input order. The score is the probability of fraud. If the call fails or the score is invalid, skip that transfer and continue.

An investigation costs **\$2** even when the transfer is legitimate. If the transfer is fraudulent, the team can prevent **80%** of the loss. Subtract the review fee from the amount you expect to save.

Keep only transfers with savings above zero. Rank them by savings, highest first. When savings are equal, put the smaller ID first in alphabetical order. Return up to `k` IDs as a tuple. Leave unused slots empty.

### Walk through the example

Reviewing `"small_transfer"` saves 50% × \$10 × 80% − \$2 = **\$2** on average. Reviewing `"large_transfer"` saves 20% × \$50 × 80% − \$2 = **\$6**. With one slot, return `("large_transfer",)`.

### Working with the model

Probabilities must be finite and between 0 and 1, inclusive. Use `Decimal(str(score))` for decimal comparisons so rounding cannot change a decision. Treat `TimeoutError` and `ModelUnavailable` as failed calls. Never retry. Let other exceptions, including `KeyError`, reach the caller.

</details>

## Test your decision · 35–45 minutes

Run `python3 -m unittest -v` from this folder. Both starter tests in [test_policy.py](test_policy.py) raise `NotImplementedError` until you implement `decide`.

Keep those tests and add at least four more, including a boundary case and a failed call. Check both the result and the calls the model received, in order. You can use a fake or `ReplayClient`. For a case that should skip the model, use `ReplayClient({})` and check that `client.calls` stays empty. An unexpected call will raise `KeyError`.

<details>
<summary>Change request · 45–55 minutes</summary>

The team wants to check large transfers even when the model fails. If a slot is available, put the largest unrecovered transfer of **\$500 or more** with a failed call or invalid score first. Break ties by ascending ID. Reserve at most one slot this way. Fill the rest from the usual ranking. If no transfer qualifies for the reserved slot, use all slots as usual.

</details>

## Debrief · 55–60 minutes

If the team adds a reviewer, how would you measure the extra fraud dollars caught? How would you estimate losses on transfers nobody checked?

Answer aloud or in `NOTES.md`.

<details>
<summary>Scoring guide for the reviewer · 100 points</summary>

Run the tests in this folder and try fresh inputs without editing the submission. Each of the first five rows has three checks worth 5 points each. For the original task alone, skip row 5 and score out of 85.

| # | Check 1 | Check 2 | Check 3 |
|---|---|---|---|
| 1 | An empty batch returns () | Recovered transfers skip scoring | Zero capacity skips all calls |
| 2 | A \$10 transfer at 25% saves nothing and stays out | At 25.1% it qualifies | A \$50 transfer at 20% outranks a \$10 transfer at 50% |
| 3 | Equal savings sort by ID | The list never exceeds k | Extra slots stay empty when no other transfer saves money |
| 4 | A timeout on a small transfer excludes it | An invalid score doesn't stop the batch | Each eligible transfer gets one call |
| 5 | A failed \$500 transfer qualifies for the reserved slot | The largest qualifying failure comes first | Even tied failures share only one reserved slot |

**Tests (15 points)**

Give 5 points each for testing a boundary, a failure and the model calls in new cases.

**Debrief (10 points)**

Give 5 points for identifying a concrete risk and 5 for a measurable check or mitigation. If no answer is available, remove these 10 points from the possible total.

Report the score for each row and the maximum possible score. For every confirmed failure, give the smallest input that reproduces it, what you expected and what happened. List untested concerns separately. Recommend one fix without writing the solution.

</details>
