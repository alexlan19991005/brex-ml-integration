# 06 · Receipt autofill

An employee uploads a photo of a café receipt and has already confirmed the currency. The receipt reader thinks it found the merchant and total. Which fields can the app safely fill in?

Write `decide` to return a dictionary containing only the changes the app should make.

## Before you code · 0–8 minutes

Which fields has the employee already confirmed? What makes a total valid? Can a good merchant suggestion survive a bad total? Try answering aloud before opening the rules.

Read [client.py](client.py) and implement `decide` in [policy.py](policy.py). Keep the supplied data classes and leave the inputs unchanged. Everything runs offline with Python 3.10+ and the standard library.

<details>
<summary>What the interviewer tells you · 8–35 minutes</summary>

`decide(item: Receipt, client: ModelClient) -> dict[str, str]`

`item.locked` lists the fields the employee has confirmed. Never include those fields in the result. If all three fields below are locked, return `{}` without calling the model.

Otherwise call `client.predict(item)` once. Each `Field` contains a name, a text value and the model's confidence in that reading. Return `{}` if the call fails. Ignore unknown names, locked fields and invalid confidence scores.

Remove spaces and other whitespace from both ends of each value before checking it.

| Field | Minimum confidence | What the app accepts |
|---|---|---|
| `merchant` | 0.80 | Any nonempty text. |
| `currency` | 0.95 | Exactly `USD` or `CAD`. |
| `total` | 0.98 | A positive amount like `7.50`. Use ASCII digits only, with at least one digit before the decimal point and exactly two after it. No signs or thousands separators. |

For each field, pick the valid reading with the highest confidence. If two valid readings tie, keep the first. Return the trimmed strings without reformatting them. Omit fields with no valid reading.

### Walk through the example

The employee locked `currency`. The reader returns `" Cafe "` at 0.80 and `"7.50"` at 0.98. Return `{"merchant": "Cafe", "total": "7.50"}`. If the reader had returned `"7.5"`, keep just the merchant.

### Working with the model

Confidence scores must be finite and between 0 and 1, inclusive. Use `Decimal(str(score))` for decimal comparisons so rounding cannot change a decision. Treat `TimeoutError` and `ModelUnavailable` as failed calls. Never retry. Let other exceptions, including `KeyError`, reach the caller.

</details>

## Test your decision · 35–45 minutes

Run `python3 -m unittest -v` from this folder. Both starter tests in [test_policy.py](test_policy.py) raise `NotImplementedError` until you implement `decide`.

Keep those tests and add at least four more, including a boundary case and a failed call. Check both the result and the calls the model received, in order. You can use a fake or `ReplayClient`. For a case that should skip the model, use `ReplayClient({})` and check that `client.calls` stays empty. An unexpected call will raise `KeyError`.

<details>
<summary>Change request · 45–55 minutes</summary>

A total is useful only if the app knows the currency. Include the total only when the employee locked the currency or your result includes a valid currency. Check all readings first, since the reader might return the currency after the total. Keep the merchant either way.

</details>

## Debrief · 55–60 minutes

Which mistakes would cost the company the most? How would you measure how often employees correct each field?

Answer aloud or in `NOTES.md`.

<details>
<summary>Scoring guide for the reviewer · 100 points</summary>

Run the tests in this folder and try fresh inputs without editing the submission. Each of the first five rows has three checks worth 5 points each. For the original task alone, skip row 5 and score out of 85.

| # | Check 1 | Check 2 | Check 3 |
|---|---|---|---|
| 1 | Skip the model when all fields are locked | Preserve individual locked fields | Ignore unrecognized fields |
| 2 | Trim the merchant name | Omit currency at 0.949 | Accept a valid total at 0.98 when currency is known |
| 3 | Reject "0.00" | Reject "1e2" | Reject "7.5" |
| 4 | Keep the first valid value on ties | Ignore invalid values even when they score highest | Return an empty dictionary on timeout |
| 5 | Omit a total without currency | Allow a total with locked currency | Allow a total when a valid currency appears later |

**Tests (15 points)**

Give 5 points each for testing a boundary, a failure and the model calls in new cases.

**Debrief (10 points)**

Give 5 points for identifying a concrete risk and 5 for a measurable check or mitigation. If no answer is available, remove these 10 points from the possible total.

Report the score for each row and the maximum possible score. For every confirmed failure, give the smallest input that reproduces it, what you expected and what happened. List untested concerns separately. Recommend one fix without writing the solution.

</details>
