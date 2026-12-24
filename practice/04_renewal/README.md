# 04 · Credit renewal

A business has a \$100 credit limit and already owes \$85. The lender wants to reduce the limit when default risk stays high, but a single bad reading could be temporary.

Write `decide` to return today's limit and explain why it changed or stayed the same.

## Before you code · 0–8 minutes

How recent must the account data be? How many high readings justify a cut? What happens if the new limit would fall below the outstanding balance? Try answering aloud before opening the rules.

Read [client.py](client.py) and implement `decide` in [policy.py](policy.py). Keep the supplied data classes and leave the inputs unchanged. Everything runs offline with Python 3.10+ and the standard library.

<details>
<summary>What the interviewer tells you · 8–35 minutes</summary>

`decide(item: Account, client: ModelClient) -> Decision`

**Check the data first.** `age_days` tells you how old the account data is. If it's more than seven days old, return `Decision(item.limit, "stale")` without calling the model. Exactly seven days is still usable.

**Compare two readings.** Call `client.predict(item)` once to estimate the chance of default in the next 30 days. If the call fails, keep the current limit with reason `"offline"`. If today's score is invalid, keep it with `"invalid"`.

`prior` is the previous estimate. Reduce the limit by **20%** only if both readings are valid and at least **8%**. If the previous reading is missing or invalid, keep the limit.

**Respect the balance.** The customer already owes `balance`, so the new limit cannot go below it. Return `Decision(new_limit, "cut")` only if the limit actually decreases. Otherwise return `Decision(item.limit, "hold")`.

Both amounts are in cents. The limit is positive and divisible by ten. The balance ranges from zero to the current limit.

### Walk through the example

Yesterday's estimate was 9% and today's is 8%. Both qualify. A 20% cut would bring the limit to \$80, but the business owes \$85. Return `Decision(8500, "cut")`. If it already owed \$100, return `Decision(10000, "hold")`.

### Working with the model

Probabilities must be finite and between 0 and 1, inclusive. Use `Decimal(str(score))` for decimal comparisons so rounding cannot change a decision. Treat `TimeoutError` and `ModelUnavailable` as failed calls. Never retry. Let other exceptions, including `KeyError`, reach the caller.

</details>

## Test your decision · 35–45 minutes

Run `python3 -m unittest -v` from this folder. Both starter tests in [test_policy.py](test_policy.py) raise `NotImplementedError` until you implement `decide`.

Keep those tests and add at least four more, including a boundary case and a failed call. Check both the result and the calls the model received, in order. You can use a fake or `ReplayClient`. For a case that should skip the model, use `ReplayClient({})` and check that `client.calls` stays empty. An unexpected call will raise `KeyError`.

<details>
<summary>Change request · 45–55 minutes</summary>

If today's valid estimate reaches **20%**, halve the original limit immediately, even without a previous reading. Apply this cut only once and respect the balance. Use `"urgent"` if the limit falls and `"hold"` otherwise. Check data age and handle model failures as before.

</details>

## Debrief · 55–60 minutes

How would you spot accounts whose limits change too often? What would tell you whether a sudden change came from the model service or the borrowers?

Answer aloud or in `NOTES.md`.

<details>
<summary>Scoring guide for the reviewer · 100 points</summary>

Run the tests in this folder and try fresh inputs without editing the submission. Each of the first five rows has three checks worth 5 points each. For the original task alone, skip row 5 and score out of 85.

| # | Check 1 | Check 2 | Check 3 |
|---|---|---|---|
| 1 | Score seven-day-old data | Skip eight-day-old data | Stale data prevents even an urgent cut |
| 2 | Two readings of 8% trigger a 20% cut | A previous 7.9% and current 8% keep the limit | A missing previous reading and current 8% keep it too |
| 3 | The limit never falls below the balance | A fully drawn account stays unchanged | An invalid prior reading cannot trigger the ordinary cut |
| 4 | A timeout preserves the limit | A current NaN gives "invalid" | An unavailable service gives "offline" |
| 5 | Exactly 20% halves the limit without a prior reading if the balance permits | The urgent cut replaces the ordinary cut | The urgent cut respects the balance |

**Tests (15 points)**

Give 5 points each for testing a boundary, a failure and the model calls in new cases.

**Debrief (10 points)**

Give 5 points for identifying a concrete risk and 5 for a measurable check or mitigation. If no answer is available, remove these 10 points from the possible total.

Report the score for each row and the maximum possible score. For every confirmed failure, give the smallest input that reproduces it, what you expected and what happened. List untested concerns separately. Recommend one fix without writing the solution.

</details>
