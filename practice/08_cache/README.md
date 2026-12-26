# 08 · The tests pass, but customers still see old suggestions

A company switched to a new model for suggesting expense accounts. For the next minute, the app still recommended the old account for a familiar merchant. After a brief outage, some merchants kept showing no suggestion even though the service had recovered.

Start with a code review. Your first deliverable is a set of regression tests and a short explanation of the failures. **Leave the implementation alone during this part.** The existing test passes.

Open [client.py](client.py) for the supplied types and model behavior. Inspect [cache.py](cache.py) and add your tests to [test_cache.py](test_cache.py). Run `python3 -m unittest -v` from this directory.

Ask what makes two requests identical, when a saved answer expires and whether it is safe to remember a timeout.

<details>
<summary>Interviewer answers · open after asking your questions</summary>

The app looks up one account name at a time. `Query` contains three exact strings. Reuse a successful answer only when the company, merchant and model version all match. Different versions can coexist. A hit must not extend the original lifetime.

The clock returns nondecreasing whole seconds. An answer saved at second 100 is reusable at 159 and expires at 160. On a miss call the model once. A timeout returns `None` for that lookup only. The next request must be able to recover immediately.

Write tests against `lookup`, its return value and `client.calls`. Leave the cache's internal data structures out of your assertions. Set `clock.return_value` to simulate elapsed time and update `client.replies[query]` to simulate recovery. Never sleep or use the network.

Reproduce the version mix-up, the expiry boundary and the outage independently. Also show that two companies sharing a merchant remain isolated. Explain which checks should pass already and which failures block release.

</details>

<details>
<summary>Change request · open after reproducing the failures</summary>

Now repair the implementation. Keep the public API unchanged. The team also needs `invalidate(self, company: str) -> None` when a company changes its ledger. Remove that company's saved answers for every version and merchant without calling the model. Prove other companies still get cache hits and that invalidating a missing company is harmless.

</details>

### Discuss

Which measurements would reveal that a high cache hit rate was hiding stale model predictions?

<details>
<summary>Reviewer guide · open after the exercise</summary>

Run the tests and try new inputs. Award each row only when all its checks pass. For a baseline review, omit the fifth row (85 possible points). If the discussion is unavailable, subtract 10 more from the maximum.

| Points | What to check |
|---:|---|
| 25 | Independent tests expose stale model versions and verify company isolation using distinct answers. |
| 20 | The tests exercise ages 59 and 60, including a hit that must not renew the answer. |
| 15 | One test proves that a timed-out request can immediately recover and verifies call counts. |
| 15 | Tests control time and replies deterministically, avoid private internals and explain failures. |
| 15 | All regressions pass after the fix. Invalidation clears only the named company across versions. |
| 10 | The answer to the discussion question uses a concrete example and explains its impact. |

</details>
