# 08 · Expense audit sampling

Finance wants to review every expense that looks risky and spot-check some that look safe. If a batch runs twice, the same expenses should come up for a spot check.

Write `decide` to return one decision per claim in the original order.

## Before you code · 0–8 minutes

Who can skip review? Which claims always need review? How can we choose the same sample if the claims arrive in a different order? Try answering aloud before opening the rules.

Read [client.py](client.py) and implement `decide` in [policy.py](policy.py). Keep the supplied data classes and leave the inputs unchanged. Everything runs offline with Python 3.10+ and the standard library.

<details>
<summary>What the interviewer tells you · 8–35 minutes</summary>

`decide(items: list[Claim], audit_bps: int, client: ModelClient) -> list[Decision]`

Each claim starts with a unique, nonempty ID. For each claim, return `Decision(claim.id, action, reason)`. Apply these rules in order.

1. If `claim.exempt` is true, approve with `"exempt"`. Skip both the model and the spot check.
2. Otherwise call `client.predict(claim)` once. It estimates the chance that the expense violates company policy. If the call fails, send the claim to review with `"offline"`. If the score is invalid, send it to review with `"invalid"`. Continue with the next claim.
3. At **5% or higher**, return `Decision(claim.id, "review", "risk")`.
4. For lower scores, use the spot check below. Return `Decision(claim.id, "review", "audit")` if selected or `Decision(claim.id, "approve", "low")` otherwise.

**How the spot check works.** `audit_bps` is an integer from 0 to 10,000. A rate of 250 targets 250 out of every 10,000 low-risk claims, or 2.5%. Give each ID a repeatable number from 0 through 9,999 so changing the order won't change who gets checked.

Encode the exact ID as UTF-8, compute its SHA-256 digest and take the first eight hexadecimal characters. Read those characters as a base-16 integer and take the remainder after division by 10,000. Select the claim only if this number is **strictly less** than `audit_bps`.

### Walk through the example

At a rate of 250, a number of 249 triggers a spot check and 250 does not. At 10,000, every low-risk claim gets checked. In the starter test, `"meal_claim"` scores 1% and `"exempt_claim"` is exempt. Return `[Decision("meal_claim", "review", "audit"), Decision("exempt_claim", "approve", "exempt")]`.

### Working with the model

Probabilities must be finite and between 0 and 1, inclusive. Treat `TimeoutError` and `ModelUnavailable` as failed calls. Never retry. Let other exceptions, including `KeyError`, reach the caller.

</details>

## Test your decision · 35–45 minutes

Run `python3 -m unittest -v` from this folder. Both starter tests in [test_policy.py](test_policy.py) raise `NotImplementedError` until you implement `decide`.

Keep those tests and add at least four more, including a boundary case and a failed call. Check both the result and the calls the model received, in order. You can use a fake or `ReplayClient`. For a case that should skip the model, use `ReplayClient({})` and check that `client.calls` stays empty. An unexpected call will raise `KeyError`.

<details>
<summary>Change request · 45–55 minutes</summary>

Batches may now contain repeated IDs. Check the whole batch before calling the model. Raise `ValueError` if the rate falls outside 0 through 10,000 or if the same ID has conflicting `exempt` values. For identical repeats, reuse the first decision even if the call timed out. Keep one result for every input position.

</details>

## Debrief · 55–60 minutes

If finance changes the sampling rate next month, how would you compare the violation rates among low-risk claims across the two months?

Answer aloud or in `NOTES.md`.

<details>
<summary>Scoring guide for the reviewer · 100 points</summary>

Run the tests in this folder and try fresh inputs without editing the submission. Each of the first five rows has three checks worth 5 points each. For the original task alone, skip row 5 and score out of 85.

| # | Check 1 | Check 2 | Check 3 |
|---|---|---|---|
| 1 | Exempt claims skip scoring | At 5% send to risk review before sampling | At 4.9% approve when the audit rate is zero |
| 2 | A rate of 10,000 samples all eligible claims | A number equal to the rate stays out | Raising the rate by one includes it |
| 3 | Reordering claims preserves each decision | Use the original UTF-8 ID | Return decisions in input order |
| 4 | Continue after a timeout | Treat negative scores as invalid | Treat NaN as invalid even at a 100% audit rate |
| 5 | Reuse the first decision even after a timeout | Reject conflicting exemptions before scoring | Reject an invalid rate before scoring |

**Tests (15 points)**

Give 5 points each for testing a boundary, a failure and the model calls in new cases.

**Debrief (10 points)**

Give 5 points for identifying a concrete risk and 5 for a measurable check or mitigation. If no answer is available, remove these 10 points from the possible total.

Report the score for each row and the maximum possible score. For every confirmed failure, give the smallest input that reproduces it, what you expected and what happened. List untested concerns separately. Recommend one fix without writing the solution.

</details>
