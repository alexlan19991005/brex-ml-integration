# 07 · Does a score of 85 warrant an investigation?

An analyst on the anti-money laundering team sees three transfers that each scored 85. One came from a small business, one from a retailer and one from a large enterprise. Large enterprises often score above 85, but small businesses rarely do.

The model measures how unusual a transfer looks. **A score of 85 does not mean an 85% chance of money laundering.** Scores can exceed 100.

Write `screen` in [screen.py](screen.py). Recommend an action and show the analyst how many comparable transfers scored lower.

Read [client.py](client.py) and [test_screen.py](test_screen.py). Ask who belongs in the comparison and what evidence the analyst needs before trusting it.

<details>
<summary>What the interviewer tells you</summary>

### Compare each transfer with its own group

The caller supplies earlier scores in `history`, grouped by customer segment. Use only the requested segment. The current transfer is absent from the history. Ignore negative scores, NaN and either infinity. Keep repeated valid scores because each represents a separate transfer.

You need at least 100 usable scores. If the group is missing or too small, return `Screening("insufficient", None, sample_size)` without calling the model. Here `sample_size` counts only usable historical scores. Use zero for a missing group.

Otherwise call `client.predict(transfer_id)` once. Count how many usable scores are **strictly lower** than the new score. Divide that count by the number of usable scores. Ties stay in the denominator.

| Group | Lower than 85 | Equal to 85 | Above 85 | Action |
|---|---:|---:|---:|---|
| Small business | 99 | 0 | 1 | Review now |
| Retail | 95 | 5 | 0 | Watch for more activity |
| Enterprise | 80 | 0 | 20 | Continue as usual |

### What to send to the analyst

Return `Screening(action, lower_count, sample_size)`. For the small business, return `Screening("review", 99, 100)`. The analyst can see both the rank and the amount of evidence behind it.

- Use `"review"` when at least 99% of earlier scores are lower.
- Use `"watch"` when at least 95% but less than 99% are lower.
- Otherwise use `"routine"`. Compare the fractions before rounding.

If the model times out, use `"offline"`. If its score is negative or nonfinite, use `"invalid"`. In both cases keep the usable sample size and set `lower_count` to `None`.

Run `python3 -m unittest -v` here. Add tests for a group that drops below 100 after cleaning, a timeout and a group with more than 100 scores.

</details>

<details>
<summary>Change request · an entire group suddenly looks unusual</summary>

After a model update, the team sees many more alerts. Before scoring a new transfer, check whether the old comparison still makes sense.

The optional `recent` dictionary contains a separate, newer set of scores. Use the same segment and cleaning rules. Check the historical sample size first. If fewer than 20 recent scores are usable, keep the original behavior.

Otherwise compare each recent score with the original history. If at least 20% of those recent scores would trigger `"review"`, return `Screening("drift", None, sample_size)` without a model call. Keep the historical sample size. Never mix the two samples.

For example, suppose four of the last 20 transfers would have gone to review under the old rules. That is exactly 20%, so return `"drift"`. If only three would have gone to review, score the new transfer as usual.

</details>

### Discuss

What would you inspect before blaming the model update for the increase in alerts? What additional evidence would you need to estimate the probability of actual wrongdoing?

<details>
<summary>Reviewer guide · 100 points</summary>

| Points | What to verify |
|---:|---|
| 25 | Two groups can produce different actions for the same score. Ties stay in the denominator. |
| 20 | Test both rank boundaries with sample sizes other than 100. Check the returned counts. |
| 15 | The function handles missing groups, invalid history, bad predictions and timeouts. |
| 15 | New tests verify what happens after cleaning and when the model must stay idle. |
| 15 | The recent sample stays separate. Test 19 and 20 observations and the exact 20% trigger. |
| 10 | The candidate distinguishes a change in scores from a change in confirmed outcomes. |

For a baseline review, omit the change request and score out of 85.

</details>
