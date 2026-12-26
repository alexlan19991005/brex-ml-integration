# 14 · Stop sending the same cash warning every morning

A treasury team receives a warning whenever next week's projected cash balance is negative. The forecast stays negative for five days. The team wants one warning when the problem starts and one message when it ends.

Implement `CashAlerts.receive`. The caller keeps a single instance alive and feeds it updates one at a time for many companies. Ask how to handle a delayed update and whether a failed forecast counts as processed.

Open [client.py](client.py) for the supplied types and model behavior. Work in [alerts.py](alerts.py) and [test_alerts.py](test_alerts.py). Run `python3 -m unittest -v` from this directory.

<details>
<summary>Interviewer answers · open after asking your questions</summary>

Each company starts without an open warning. Version numbers are positive integers local to that company. They can skip numbers and arrive out of order. Ignore any version at or below the last successfully processed version for that company, without calling the model.

For a newer update, call `predict(update)` once. It returns a signed projected balance in cents. Open a warning when the balance falls below zero. Resolve an open warning when the balance returns to zero or above. Only a change in warning state produces an `Alert`. Use the company and version of the incoming event.

| Update for Cafe | Forecast | Return |
|---|---:|---|
| 1 | 500 | `None` |
| 3 | −20 | `Alert("Cafe", 3, "open")` |
| 2 | No call | `None` |
| 4 | −80 | `None` |
| 5 | 0 | `Alert("Cafe", 5, "resolve")` |

Record a successful version even if it produces no message. If the client times out, return `None` and leave both state and version untouched. No automatic retry. A later delivery of that version can try again unless a newer success has superseded it. The test client’s `forecasts` dictionary can be updated between calls to simulate recovery.

Test interleaved companies, a redelivered timeout and a second shortfall after recovery. Store only the latest state needed for each company.

</details>

<details>
<summary>Change request · open after the first version works</summary>

A worker restarts during an incident. Add `snapshot(self) -> dict[str, tuple[int, bool]]` and an optional `initial` argument to the constructor after `client`. Each entry records the last successful version and whether a warning is open. Include healthy companies too. Restored instances must behave like uninterrupted ones. Updating the caller's dictionary or a returned snapshot must not modify a running worker.

</details>

### Discuss

If the worker crashes after sending a message but before persisting its state, what would help the receiver recognize a duplicate?

<details>
<summary>Reviewer guide · open after the exercise</summary>

Run the tests and try new inputs. Award each row only when all its checks pass. For a baseline review, omit the fifth row (85 possible points). If the discussion is unavailable, subtract 10 more from the maximum.

| Points | What to check |
|---:|---|
| 25 | Each company opens and resolves exactly once per episode, including recovery at zero. |
| 20 | Successful updates advance the version even without an alert. Stale or duplicate inputs skip scoring. |
| 15 | A timeout changes nothing. A redelivery can succeed and companies remain independent. |
| 15 | New tests cover interleaving, redelivery and another episode with explicit client calls. |
| 15 | Snapshots preserve healthy and open states across restarts without sharing mutable dictionaries. |
| 10 | The answer to the discussion question uses a concrete example and explains its impact. |

</details>
