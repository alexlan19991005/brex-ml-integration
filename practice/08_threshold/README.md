# 08 · Which payments should the bank decline?

A bank wants to minimize the money it loses to fraud. It will accept at most **two mistaken declines per 100 legitimate payments**. The fraud model already scores payments. Your job is to find a cutoff that meets that limit.

Write two functions in [evaluate.py](evaluate.py).

1. In `select_threshold`, use past payments with known outcomes to choose a cutoff.
2. In `should_decline`, apply that cutoff to a new payment before you know whether it is fraudulent.

Leave `validate_threshold` for the change request.

Read [client.py](client.py) and [test_evaluate.py](test_evaluate.py). Ask which payments belong in the denominator and what to do if two cutoffs catch the same amount of fraud.

<details>
<summary>What the interviewer tells you</summary>

### How a cutoff changes the outcome

The bank declines a payment when its score equals or exceeds the cutoff. Scores and cutoffs use integer basis points from 0 to 10,000. A cutoff of 6,500 means 65%.

The first test uses 52 payments. Here is what the bank knows about them.

| Payments | Model score | Confirmed outcome |
|---|---:|---|
| One payment of USD 100 | 95% | Fraud |
| One hotel stay | 80% | Legitimate |
| One payment of USD 2,000 | 65% | Fraud |
| One train ticket | 50% | Legitimate |
| 48 other purchases | 1% each | Legitimate |

The bank is considering three cutoffs.

| Cutoff | Legitimate payments declined | Fraud dollars caught | Meets the limit? |
|---|---|---:|---|
| 90% | 0 of 50 | 100 | Yes |
| 65% | 1 of 50 | 2,100 | Yes |
| 50% | 2 of 50 | 2,100 | No |

Choose 65%. At that cutoff the bank catches both fraudulent payments and wrongly declines exactly 2% of legitimate ones. The denominator is 50, even though the file contains 52 payments.

### Choose the cutoff

Each row in `history` has a unique ID, a positive amount in cents and a confirmed outcome. Call `client.predict(transaction_id)` once per row. The client replays the score at payment time. Reuse those scores across all candidate cutoffs.

The caller supplies valid candidate cutoffs. Use only those candidates. Among the cutoffs that meet the 2% limit, maximize the sum of fraudulent cents declined. If that sum ties, prefer fewer mistaken declines. If both tie, choose the higher cutoff. Never round the rate before checking the limit.

Return the winning `Report`. For the example, return `Report(6500, 1, 50, 210_000, 210_000)`. The bank would decline one of the 50 legitimate payments. It would catch all 210,000 cents of fraud. These counts and amounts explain the last four fields.

Return `None` without calling the model if there are no candidates or no legitimate payments. Also return `None` if no cutoff qualifies. A timeout or a score outside the valid range makes the entire comparison unreliable. Stop at the first such row and return `None`. Never silently drop a difficult payment.

### Apply the cutoff

In `should_decline`, request one score for a new payment. Return `True` if the score reaches the chosen cutoff. On timeout or an invalid score, return `False` under the bank's fallback policy. Do not retry. Unexpected exceptions should reach the caller.

Run `python3 -m unittest -v` here. Add tests for both tie rules, a missing denominator and a failed prediction. Explain how you would compute the share of all fraud dollars caught from the report.

</details>

<details>
<summary>Change request · did the cutoff hold up the next month?</summary>

Keep the chosen cutoff fixed. In `validate_threshold`, apply it once to a separate month of labeled payments. Do not search for a better cutoff on that month.

The bank now wants evidence that the false decline rate stays within 2%. Use the supplied `upper_false_decline_rate(false_declines, legitimate)` in [client.py](client.py). The helper returns a one-sided 95% Wilson upper bound as a fraction. This gives the bank a way to account for uncertainty when it has seen only a few legitimate payments. For this exercise assume independent payments.

Return `True` only if the upper bound is at most 0.02. Apply the same data checks as in selection and return `False` if the evaluation cannot run. Try zero mistaken declines among 50 legitimate payments and then among 500. Explain why the bank treats those results differently.

</details>

### Discuss

At the 65% cutoff, what fraction of declined payments were fraudulent? What fraction of all fraudulent payments did the bank catch? How do those measures differ from the share of fraud dollars caught?

If the bank rarely learns whether a declined payment was fraudulent, how could that affect your choice of cutoff? What evidence would help you judge whether the next month's customers resemble those in the evaluation?

<details>
<summary>Reviewer guide · 100 points</summary>

| Points | What to verify |
|---:|---|
| 25 | The 2% limit uses legitimate payments only. The objective uses fraud dollars. |
| 20 | The function returns the right counts and amounts. Both tie rules work with unsorted candidates. |
| 15 | Scores are reused. Empty inputs, outages and invalid scores have the specified outcomes. |
| 15 | New tests cover ties, failures and a missing denominator. Live scoring includes equality. |
| 15 | The holdout uses the original cutoff and the upper bound. Insufficient evidence fails the check. |
| 10 | The candidate explains how missing outcomes or a changing population can bias the result. |

For a baseline review, omit the change request and score out of 85.

</details>
