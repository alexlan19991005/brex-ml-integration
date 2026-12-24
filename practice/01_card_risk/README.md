# 01 · Card authorization

An employee taps their company card to pay for a \$10 lunch. The card issuer has three choices. It can let the payment go through, ask the employee to verify the purchase, or turn it down.

Write `decide` to choose the action that costs the issuer the least on average.

## Before you code · 0–8 minutes

What does verification cost? Does it catch every fraudulent payment? What happens if we turn down a real customer? Try answering aloud before opening the rules.

Read [client.py](client.py) and implement `decide` in [policy.py](policy.py). Keep the supplied data classes and leave the inputs unchanged. Everything runs offline with Python 3.10+ and the standard library.

<details>
<summary>What the interviewer tells you · 8–35 minutes</summary>

`decide(item: Purchase, client: ModelClient) -> Decision`

**Start with the card.** In `Purchase("lunch", 1000, False)`, `"lunch"` identifies the purchase, `1000` means \$10 in cents, and `False` means the card is active. Purchases always cost more than zero. If `frozen` is true, return `Decision("decline", "frozen")` without calling the model.

**For an active card**, call `client.predict(item)` once. A score of `0.01` means the model estimates a 1% chance that this purchase is fraudulent.

| Action | If the purchase is legitimate | If the purchase is fraudulent |
|---|---|---|
| `approve` | The payment goes through at no cost to the issuer. | The issuer loses the full purchase amount. |
| `challenge` | Verification costs \$1. | Verification costs \$1 and stops 80% of fraud. The issuer loses the full amount on the other 20%. |
| `decline` | Turning away a legitimate customer costs \$8. | The issuer loses nothing. |

Compare the expected costs before rounding. If two actions cost the same, prefer `decline`, then `challenge`, then `approve`. Return the winning action with reason `"cost"`.

**What if the model can't give you a usable score?** Ask the employee to verify the purchase. Return `Decision("challenge", "offline")` if the call fails or `Decision("challenge", "invalid")` if the score is invalid.

### Walk through the example

For the \$10 lunch at 1% fraud risk, imagine 100 similar purchases. On average, one is fraudulent and 99 are legitimate.

- Approving all 100 loses \$10 in total, or **\$0.10 per purchase**.
- Verifying all 100 costs \$100 in fees plus \$2 in expected fraud losses, or **\$1.02 per purchase**.
- Declining all 100 costs 99 × \$8, or **\$7.92 per purchase**.

Approving costs the least, so return `Decision("approve", "cost")`.

### Working with the model

Probabilities must be finite and between 0 and 1, inclusive. Use `Decimal(str(score))` for decimal comparisons so rounding cannot change a decision. Treat `TimeoutError` and `ModelUnavailable` as failed calls. Never retry. Let other exceptions, including `KeyError`, reach the caller.

</details>

## Test your decision · 35–45 minutes

Run `python3 -m unittest -v` from this folder. Both starter tests in [test_policy.py](test_policy.py) raise `NotImplementedError` until you implement `decide`.

Keep those tests and add at least four more, including a boundary case and a failed call. Check both the result and the calls the model received, in order. You can use a fake or `ReplayClient`. For a case that should skip the model, use `ReplayClient({})` and check that `client.calls` stays empty. An unexpected call will raise `KeyError`.

<details>
<summary>Change request · 45–55 minutes</summary>

The issuer now requires extra care for purchases of **\$1,000 or more** (`100000` cents). For an active card with a valid score, compare only verification and decline. Return the cheaper action with reason `"restricted"`. Decline still wins a tie. Keep the original rules for frozen cards, failed calls and invalid scores.

</details>

## Debrief · 55–60 minutes

How would you tell whether verification drives legitimate customers away? How would you find out how much fraud got through on approved purchases?

Answer aloud or in `NOTES.md`.

<details>
<summary>Scoring guide for the reviewer · 100 points</summary>

Run the tests in this folder and try fresh inputs without editing the submission. Each of the first five rows has three checks worth 5 points each. For the original task alone, skip row 5 and score out of 85.

| # | Check 1 | Check 2 | Check 3 |
|---|---|---|---|
| 1 | A \$100 purchase at 0.1% risk is approved | at 10% it requires verification | at 90% it is declined. |
| 2 | A \$10 purchase at 12.5% goes to verification on a tie | a frozen card skips scoring | 100% fraud risk leads to decline. |
| 3 | NaN returns "invalid" | a timeout returns "offline" | an unavailable service returns "offline". |
| 4 | A successful request makes one call | a failed request is never retried | KeyError propagates. |
| 5 | At 0% risk, \$999.99 is approved | \$1,000 requires verification | a frozen card is still declined. |

**Tests (15 points)**

Give 5 points each for testing a boundary, a failure and the model calls in new cases.

**Debrief (10 points)**

Give 5 points for identifying a concrete risk and 5 for a measurable check or mitigation. If no answer is available, remove these 10 points from the possible total.

Report the score for each row and the maximum possible score. For every confirmed failure, give the smallest input that reproduces it, what you expected and what happened. List untested concerns separately. Recommend one fix without writing the solution.

</details>
