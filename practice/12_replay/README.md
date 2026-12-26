# 12 · How much fraud would each review policy have caught?

The fraud team wants to compare several review thresholds on last quarter's transfers. Recent fraud reports are still coming in. Counting every unreported transfer as legitimate would make the comparison misleading.

Build `replay` to produce a report for **each** threshold. The team wants to see review workload and fraud dollars missed, even when the model was offline. Ask when outcomes are mature and which transfers belong in the totals.

Open [client.py](client.py) for the supplied types and model behavior. Work in [evaluate.py](evaluate.py) and [test_evaluate.py](test_evaluate.py). Run `python3 -m unittest -v` from this directory.

<details>
<summary>Interviewer answers · open after asking your questions</summary>

Each transfer has a unique ID, integer day, positive amount in cents and an eventual fraud label. `None` means that the outcome is unknown. Only use rows at least 30 days old on `as_of_day` with a known label. For example, on day 100, include day 70 but exclude day 71, even if a fraud report has already arrived.

The supplied client replays the score available at transfer time, an integer from 0 to 100. Score each eligible transfer once in input order. Reuse the same scores for all thresholds. An empty threshold list returns `[]` without any calls. Preserve the requested order and repeated thresholds.

Review a transfer when its score meets or exceeds the threshold. A timeout counts as unscored and gets no review. For this exercise assume review catches all fraud it sees.

| Transfer | Amount | Confirmed fraud? | Score | Reviewed at 75? |
|---|---:|---|---:|---|
| rent | 8000 cents | Yes | 90 | Yes |
| taxi | 500 cents | No | 75 | Yes |
| meal | 200 cents | Yes | 30 | No |

Return `Report(75, 2, 8000, 200, 0)`. Count every review, including false alarms. Count only fraudulent cents in `caught_cents` and `missed_cents`. A fraudulent timeout contributes to missed cents and increments `unscored`. If no rows qualify, return zero counts for each threshold.

Add a test showing that caught plus missed fraud cents stays the same across thresholds, including a timeout and an unknown label.

</details>

<details>
<summary>Change request · open after the first version works</summary>

If `daily_capacity` is a nonnegative integer, the team can perform only that many reviews per transfer day at each threshold. Process transfers in file order within each day, even when days are interleaved. Overflow goes unreviewed. No unused slots carry over. Still score all eligible rows for the outage count. Check capacity zero and the first transfer of a new day.

</details>

### Discuss

Which bias would remain if only reviewed transfers ever got a final fraud label?

<details>
<summary>Reviewer guide · open after the exercise</summary>

Run the tests and try new inputs. Award each row only when all its checks pass. For a baseline review, omit the fifth row (85 possible points). If the discussion is unavailable, subtract 10 more from the maximum.

| Points | What to check |
|---:|---|
| 25 | Reports use only mature labeled transfers, including the exact age boundary. |
| 20 | Counts and dollar totals handle false alarms, missed fraud and timeouts. |
| 15 | Requested threshold order and duplicates survive without extra predictions. |
| 15 | Tests check conservation of fraud dollars, unknown labels and the call list. |
| 15 | Capacity resets independently for every day and threshold. Overflow affects missed dollars. |
| 10 | The answer to the discussion question uses a concrete example and explains its impact. |

</details>
