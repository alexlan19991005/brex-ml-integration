# 07 · Duplicate invoices

A vendor sends a \$100 invoice. Finance finds two earlier payments that might cover the same bill. Paying twice would waste \$100, but asking a person to check costs \$3.

Write `decide` to pay the invoice or send it to a reviewer. If you flag a likely duplicate, tell the reviewer which earlier payment to inspect.

## Before you code · 0–8 minutes

Can the list contain the current invoice or the same payment twice? How should several possible matches affect one payment decision? Try answering aloud before opening the rules.

Read [client.py](client.py) and implement `decide` in [policy.py](policy.py). Keep the supplied data classes and leave the inputs unchanged. Everything runs offline with Python 3.10+ and the standard library.

<details>
<summary>What the interviewer tells you · 8–35 minutes</summary>

`decide(item: Invoice, client: ModelClient) -> Decision`

`item.cents` is the invoice amount in cents and is always greater than zero. Walk through `item.prior_ids` in order. Skip the invoice's own ID and keep only the first occurrence of each earlier ID. If nothing remains, return `Decision("pay", None, "clear")` without calling the model.

For each remaining ID, call `client.predict(Pair(item.id, old_id))` once. The score estimates the chance that this earlier payment covered the new invoice. Stop on the first failed call or invalid score. Return `Decision("review", None, "offline")` for a failure or `Decision("review", None, "invalid")` for an invalid score. Discard any earlier match in either case.

Use the **highest** probability as the duplicate risk. Adding scores could count the same bill twice. If scores tie, choose the earlier payment whose ID sorts first alphabetically.

A reviewer catches every duplicate for \$3. Paying a duplicate loses the entire invoice amount. If the expected loss from paying is at least \$3, return `Decision("review", best_match_id, "risk")`. Otherwise return `Decision("pay", None, "clear")`.

### Walk through the example

The list contains `"invoice_new"`, `"payment_02"`, `"payment_02"` and `"payment_01"`. Skip the invoice itself. Score payment 02 once, then payment 01. Both score 3%, so payment 01 wins the tie. The expected loss is 3% × \$100 = \$3. Review wins the cost tie, so return `Decision("review", "payment_01", "risk")`.

### Working with the model

Probabilities must be finite and between 0 and 1, inclusive. Use `Decimal(str(score))` for decimal comparisons so rounding cannot change a decision. Treat `TimeoutError` and `ModelUnavailable` as failed calls. Never retry. Let other exceptions, including `KeyError`, reach the caller.

</details>

## Test your decision · 35–45 minutes

Run `python3 -m unittest -v` from this folder. Both starter tests in [test_policy.py](test_policy.py) raise `NotImplementedError` until you implement `decide`.

Keep those tests and add at least four more, including a boundary case and a failed call. Check both the result and the calls the model received, in order. You can use a fake or `ReplayClient`. For a case that should skip the model, use `ReplayClient({})` and check that `client.calls` stays empty. An unexpected call will raise `KeyError`.

<details>
<summary>Change request · 45–55 minutes</summary>

If a score is exactly `1.0`, block payment immediately, even for an invoice under \$3. Return `Decision("block", old_id, "exact")` for the first exact match. Never call the model again after a failure, an invalid score or an exact match.

</details>

## Debrief · 55–60 minutes

A duplicate can slip through if the earlier payment never appears in the list. How would you measure those misses separately from model errors?

Answer aloud or in `NOTES.md`.

<details>
<summary>Scoring guide for the reviewer · 100 points</summary>

Run the tests in this folder and try fresh inputs without editing the submission. Each of the first five rows has three checks worth 5 points each. For the original task alone, skip row 5 and score out of 85.

| # | Check 1 | Check 2 | Check 3 |
|---|---|---|---|
| 1 | Skip the invoice's own ID | Score repeated IDs once | Pay if no comparisons remain |
| 2 | For \$100, review at 3% | Pay at 2.9% | Pay even with two separate 2% matches |
| 3 | The highest probability wins | The smaller ID wins an ordinary tie | Calls follow the order of first appearance |
| 4 | Stop at an invalid score | Stop on timeout | A service failure discards earlier matches |
| 5 | An exact match blocks even a \$1 invoice | Stop calling after the first exact match | A failure stops the search before a later exact match |

**Tests (15 points)**

Give 5 points each for testing a boundary, a failure and the model calls in new cases.

**Debrief (10 points)**

Give 5 points for identifying a concrete risk and 5 for a measurable check or mitigation. If no answer is available, remove these 10 points from the possible total.

Report the score for each row and the maximum possible score. For every confirmed failure, give the smallest input that reproduces it, what you expected and what happened. List untested concerns separately. Recommend one fix without writing the solution.

</details>
