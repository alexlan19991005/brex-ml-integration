# 09 · Put model results back on the right expenses

Finance uploads a card statement. The same café appears twice and the model sends predictions back in a different order. Yesterday the app labeled someone's coffee as a train ticket.

Build `categorize` so every row receives the right category. Ask how many vendors fit in a request, whether responses are complete and how the caller represents a missing result.

Open [client.py](client.py) for the supplied types and model behavior. Work in [batch.py](batch.py) and [test_batch.py](test_batch.py). Run `python3 -m unittest -v` from this directory.

<details>
<summary>Interviewer answers · open after asking your questions</summary>

The input lists one vendor ID per expense. Return a list of category strings or `None` in exactly that order. Within this upload, use the same result for every occurrence of a vendor.

The API accepts a tuple of up to three distinct vendor IDs. Send each vendor once in order of first appearance, filling each request before starting the next one. The last request may be smaller. For empty input return `[]` without a call.

| Input rows | Requests in order | Replies in order | Output rows |
|---|---|---|---|
| cafe, rail, cafe, inn, taxi | (cafe, rail, inn) then (taxi,) | inn → Hotel, cafe → Meals, then taxi → Travel | Meals, None, Meals, Hotel, Travel |

Each reported category is a nonempty string. Use only predictions for IDs in that particular request. If any ID appears more than once in a reply, discard every prediction for that ID, even if they agree. A timeout leaves the whole request unresolved. Keep every other usable result and finish the upload. No retries yet.

`BatchClient` consumes one scripted reply per call and records requests in `calls`. Add a test where a reply contains a vendor from a different request, and another where one duplicate appears beside a valid result.

</details>

<details>
<summary>Change request · open after the first version works</summary>

When `retry_missing=True`, run one more round after all initial batches finish. Send only unresolved vendors, including timeout and duplicate cases. Use their original first-seen order and the same limit of three. Do not request a successful vendor again. Leave any remaining gaps as `None`.

</details>

### Discuss

At what point would you show the partially categorized statement to the user instead of waiting for another request?

<details>
<summary>Reviewer guide · open after the exercise</summary>

Run the tests and try new inputs. Award each row only when all its checks pass. For a baseline review, omit the fifth row (85 possible points). If the discussion is unavailable, subtract 10 more from the maximum.

| Points | What to check |
|---:|---|
| 25 | Reordered results and repeated vendors map back to the correct rows. |
| 20 | Requests are full where possible and preserve first appearance across the entire upload. |
| 15 | Timeouts, missing IDs, extra IDs and duplicate responses cannot corrupt a valid neighbor. |
| 15 | Tests check the exact requests and the final positions of missing results. |
| 15 | A single second round regroups unresolved vendors without retrying successes. |
| 10 | The answer to the discussion question uses a concrete example and explains its impact. |

</details>
