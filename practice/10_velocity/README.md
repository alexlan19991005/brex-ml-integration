# 10 · Reconstruct what the fraud model knew at checkout

The fraud team is replaying card activity. Its model needs the count and total value of earlier attempts on this card in the last ten minutes. A replay that includes the purchase being scored makes even a customer's first purchase look suspicious.

Implement `flag_attempts`. The client already returns a yes/no alert. Your work is to build the inputs it should have received at the time.

Open [client.py](client.py) for the supplied types and model behavior. Work in [features.py](features.py) and [test_features.py](test_features.py). Run `python3 -m unittest -v` from this directory.

Ask how precise the timestamps are, what happens at the ten-minute boundary and whether a flagged attempt counts toward future activity.

<details>
<summary>Interviewer answers · open after asking your questions</summary>

Every row is a separate attempt, including repeated amounts and flagged purchases. Minutes are integers on one continuous timeline. Initially the rows are sorted by minute. For an attempt at minute `t`, use only attempts on that card from `t - 10` through `t - 1`, inclusive. Two rows stamped with the same minute cannot see each other.

| Minute | Card | Amount in cents | Features sent to the client |
|---:|---|---:|---|
| 2 | Meals | 500 | count 0, total 0 |
| 9 | Travel | 800 | count 0, total 0 |
| 12 | Meals | 300 | count 1, total 500 |
| 12 | Meals | 600 | count 1, total 500 |
| 13 | Meals | 200 | count 2, total 900 |

At minute 13 the purchase from minute 2 has expired. Both purchases from minute 12 count, even though they could not see each other when they were scored.

Call `predict` once per row, in chronological order with input order breaking ties. Return the resulting booleans in original input order. The client records every feature vector and returns false for an unknown vector. Tests must inspect `client.calls` because different inputs can give the same alert.

A day can contain 100,000 attempts. Process sorted data in one pass without scanning all previous attempts for every row. Do not mutate the input. Add tests for interleaved cards and for a gap long enough to empty the window.

</details>

<details>
<summary>Change request · open after the first version works</summary>

An export sometimes arrives out of order. When `unordered=True`, reconstruct the same chronological calls you would have made on a sorted export, keeping equal-minute rows in their original order. Return alerts in the original file order. A sort is allowed for this mode. Write a test where the first row in the file happened last.

</details>

### Discuss

How would you catch a discrepancy between the live feature values and the ones used for training?

<details>
<summary>Reviewer guide · open after the exercise</summary>

Run the tests and try new inputs. Award each row only when all its checks pass. For a baseline review, omit the fifth row (85 possible points). If the discussion is unavailable, subtract 10 more from the maximum.

| Points | What to check |
|---:|---|
| 25 | Inputs exclude both the current attempt and every other attempt from the same minute. |
| 20 | Ten minutes ago counts. Eleven minutes ago does not. Cards never share history. |
| 15 | The sorted path scales without rescanning the full history. Every attempt gets one call. |
| 15 | Tests assert feature vectors as well as alerts for interleaved cards and gaps. |
| 15 | Unordered exports preserve chronological calls and return alerts to their original positions. |
| 10 | The answer to the discussion question uses a concrete example and explains its impact. |

</details>
