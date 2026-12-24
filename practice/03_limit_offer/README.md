# 03 · Credit limit offers

A business asks for a \$1,000 credit line. The lender could offer \$500, offer the full \$1,000, or decline. The business may be more likely to default if it borrows more.

Write `decide` to choose the offer that earns the most money on average while meeting the lender's risk rules.

## Before you code · 0–8 minutes

Does each limit have its own default probability? What does the lender earn if the customer repays, and what does it lose if they default? Try answering aloud before opening the rules.

Read [client.py](client.py) and implement `decide` in [policy.py](policy.py). Keep the supplied data classes and leave the inputs unchanged. Everything runs offline with Python 3.10+ and the standard library.

<details>
<summary>What the interviewer tells you · 8–35 minutes</summary>

`decide(item: Application, client: ModelClient) -> Decision`

`Application.requested` is the most the business wants to borrow, in cents. Call `client.predict(item)` once to get all available offers. Each `Offer` has a distinct positive `limit_cents` and a `pd`, the probability of default within 90 days. Consider only the limits the model returns.

Discard any offer above the requested amount or with an invalid default probability. The lender accepts up to **4%** default risk, including exactly 4%.

For each remaining offer, the lender earns **3% of the limit** if the customer repays and loses **60% of the limit** if the customer defaults. It pays **\$5** to issue the offer in either case. Weight each outcome by its probability, then subtract the fee once.

Choose the highest expected profit above zero. If profits tie, choose the smaller limit. Return `Decision(limit_cents, "offer")`. Return `Decision(0, "none")` if the model returns no offers or none qualifies. If the call fails, return `Decision(0, "offline")`.

### Walk through the example

The model returns `Offer(50000, 0.01)` and `Offer(100000, 0.04)`.

| Limit | Expected earnings from repayment | Expected loss from default | Profit after the \$5 fee |
|---|---|---|---|
| \$500 | 99% × \$15 = \$14.85 | 1% × \$300 = \$3 | \$6.85 |
| \$1,000 | 96% × \$30 = \$28.80 | 4% × \$600 = \$24 | −\$0.20 |

The \$500 offer earns more, so return `Decision(50000, "offer")`.

### Working with the model

Probabilities must be finite and between 0 and 1, inclusive. Use `Decimal(str(score))` for decimal comparisons so rounding cannot change a decision. Treat `TimeoutError` and `ModelUnavailable` as failed calls. Never retry. Let other exceptions, including `KeyError`, reach the caller.

</details>

## Test your decision · 35–45 minutes

Run `python3 -m unittest -v` from this folder. Both starter tests in [test_policy.py](test_policy.py) raise `NotImplementedError` until you implement `decide`.

Keep those tests and add at least four more, including a boundary case and a failed call. Check both the result and the calls the model received, in order. You can use a fake or `ReplayClient`. For a case that should skip the model, use `ReplayClient({})` and check that `client.calls` stays empty. An unexpected call will raise `KeyError`.

<details>
<summary>Change request · 45–55 minutes</summary>

The lender will now accept at most **\$30 in expected principal loss** per offer. Multiply the probability of default by 60% of the limit. Keep offers at exactly \$30. Remove those above \$30 before comparing profits, so a smaller offer can still win.

</details>

## Debrief · 55–60 minutes

You can observe repayment only for customers who received credit. How would you check whether the lender turned down good applicants?

Answer aloud or in `NOTES.md`.

<details>
<summary>Scoring guide for the reviewer · 100 points</summary>

Run the tests in this folder and try fresh inputs without editing the submission. Each of the first five rows has three checks worth 5 points each. For the original task alone, skip row 5 and score out of 85.

| # | Check 1 | Check 2 | Check 3 |
|---|---|---|---|
| 1 | Skip limits above the request | Allow an exact match | Return zero with "none" for an empty list |
| 2 | At 4% risk a \$1,000 limit loses \$0.20 after fees | A \$2,000 limit earns \$4.60 at 4% but fails the risk rule at 4.01% | A \$100 limit loses money even at zero risk |
| 3 | \$500 at 1% beats \$1,000 at 4% | The smaller limit wins a profit tie | Reordering offers leaves the decision unchanged |
| 4 | Skip only the offer with an invalid probability | A timeout returns zero with "offline" | One call covers every limit |
| 5 | At 2% risk a \$2,500 limit meets the loss cap | \$2,500.01 exceeds it | A smaller eligible offer can still win |

**Tests (15 points)**

Give 5 points each for testing a boundary, a failure and the model calls in new cases.

**Debrief (10 points)**

Give 5 points for identifying a concrete risk and 5 for a measurable check or mitigation. If no answer is available, remove these 10 points from the possible total.

Report the score for each row and the maximum possible score. For every confirmed failure, give the smallest input that reproduces it, what you expected and what happened. List untested concerns separately. Recommend one fix without writing the solution.

</details>
