# 05 · Category autofill

An employee submits an expense. The app can suggest a category such as Food or Taxi, but a wrong suggestion means extra work for the employee.

Write `decide` to keep an existing choice, suggest one category, or leave the field blank.

## Before you code · 0–8 minutes

Which categories does this company allow? How confident must the model be? What if the two best guesses are almost tied? Try answering aloud before opening the rules.

Read [client.py](client.py) and implement `decide` in [policy.py](policy.py). Keep the supplied data classes and leave the inputs unchanged. Everything runs offline with Python 3.10+ and the standard library.

<details>
<summary>What the interviewer tells you · 8–35 minutes</summary>

`decide(item: Expense, client: ModelClient) -> Decision`

If `item.existing` is anything other than `None`, return `Decision(item.existing, "existing")` without calling the model. Keep the employee's choice even if the company no longer lists it. If the field is blank and `item.allowed` is empty, return `Decision(None, "empty")` without a call.

Otherwise call `client.predict(item)` once. Each candidate has a category name and an independent confidence score. The scores need not add up to one. If the call fails, return `Decision(None, "offline")`.

1. Keep only valid scores whose labels exactly match an allowed category. If a label appears more than once, keep its highest valid score.
2. If nothing remains, return `Decision(None, "empty")`.
3. Compare the two best **distinct** categories. If only one remains, use zero as the second score.
4. Suggest the leader only if its score is at least `0.80` and its lead is at least `0.10`. Return `Decision(best_label, "suggest")` if both conditions hold. Otherwise return `Decision(None, "uncertain")`.

### Walk through the example

The model gives Food 0.80, Food 0.79 and Taxi 0.70. The two Food guesses describe the same choice. Compare 0.80 with 0.70. The lead is exactly 0.10, so return `Decision("Food", "suggest")`. If Taxi scored 0.71, the lead would be too small.

### Working with the model

Category scores must be finite and between 0 and 1, inclusive. Use `Decimal(str(score))` for decimal comparisons so rounding cannot change a decision. Treat `TimeoutError` and `ModelUnavailable` as failed calls. Never retry. Let other exceptions, including `KeyError`, reach the caller.

</details>

## Test your decision · 35–45 minutes

Run `python3 -m unittest -v` from this folder. Both starter tests in [test_policy.py](test_policy.py) raise `NotImplementedError` until you implement `decide`.

Keep those tests and add at least four more, including a boundary case and a failed call. Check both the result and the calls the model received, in order. You can use a fake or `ReplayClient`. For a case that should skip the model, use `ReplayClient({})` and check that `client.calls` stays empty. An unexpected call will raise `KeyError`.

<details>
<summary>Change request · 45–55 minutes</summary>

Employees can still choose `"Other"` themselves, but the app should never suggest it. Preserve existing choices first. Then remove `"Other"` from the allowed categories. If none remain, skip the model and return `Decision(None, "empty")`.

</details>

## Debrief · 55–60 minutes

Some employees may accept a suggestion just to finish the form. How would you check whether the suggestion was actually correct?

Answer aloud or in `NOTES.md`.

<details>
<summary>Scoring guide for the reviewer · 100 points</summary>

Run the tests in this folder and try fresh inputs without editing the submission. Each of the first five rows has three checks worth 5 points each. For the original task alone, skip row 5 and score out of 85.

| # | Check 1 | Check 2 | Check 3 |
|---|---|---|---|
| 1 | Keep the existing choice | Skip the model if no categories are allowed | Ignore a disallowed category even if it scores highest |
| 2 | Keep each label's highest score | Handle unsorted candidates | Leave the field blank when leaders tie |
| 3 | Suggest a single label at 0.80 | Suggest the leader at 0.80 versus 0.70 | Leave the field blank at 0.85 versus 0.76 |
| 4 | Ignore NaN | Return "empty" if every score is invalid | Return "offline" on timeout |
| 5 | Skip the model if only Other is allowed | Removing Other lets an eligible runner-up win | Preserve an existing choice of Other |

**Tests (15 points)**

Give 5 points each for testing a boundary, a failure and the model calls in new cases.

**Debrief (10 points)**

Give 5 points for identifying a concrete risk and 5 for a measurable check or mitigation. If no answer is available, remove these 10 points from the possible total.

Report the score for each row and the maximum possible score. For every confirmed failure, give the smallest input that reproduces it, what you expected and what happened. List untested concerns separately. Recommend one fix without writing the solution.

</details>
