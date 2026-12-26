# 13 · A merchant lookup costs money every time it runs

A card statement shows `SQ CAFE` where the employee expects a recognizable business name. A small local model can handle most purchases. A second provider has better coverage but charges for every request, including timeouts.

Write `enrich_statement`. For each row return the merchant name, if known, and how you got it. Ask when to trust the local model, who pays for failures and whether repeated charges should consume the budget twice.

Open [client.py](client.py) for the supplied types and model behavior. Work in [enrich.py](enrich.py) and [test_enrich.py](test_enrich.py). Run `python3 -m unittest -v` from this directory.

<details>
<summary>Interviewer answers · open after asking your questions</summary>

Each input string is the raw text from one statement row. Compare strings exactly. Work through distinct descriptions in order of first appearance. Finish one before starting the next. Reuse its final outcome for every repeat in this call only. Preserve the order and length of the statement.

1. Ask the local client first. Its `Guess` contains a nonempty name and an integer confidence from 0 to 100. At 90 or above return `Merchant(name, "local")`.
2. A lower score or a local timeout needs a paid lookup. If no paid calls remain, return `Merchant(None, "budget")`. A zero budget still permits local lookups.
3. Charge one unit for every paid attempt. A name gives `Merchant(name, "paid")`, a `None` response gives `Merchant(None, "unknown")` and a timeout gives `Merchant(None, "offline")`. Never retry or display the weak local guess.

The caller supplies a nonnegative integer budget. Both clients expose `predict(descriptor)`. The paid client returns a nonempty name or `None` on a successful call. Unexpected exceptions propagate. For example, two identical taxi charges followed by a hotel stay need only two local calls. If the first paid lookup times out and uses the last unit, the hotel can still get a name from a strong local prediction.

Add tests that distinguish an empty paid result from an outage and prove that a later statement starts with a fresh budget.

</details>

<details>
<summary>Change request · open after the first version works</summary>

Finance can supply verified names through `overrides` for this statement. An exact match returns `Merchant(name, "verified")` and must never reach either model. Demonstrate that a saved call can now be used on a later row. The same raw text in a different company's statement must not inherit the override.

</details>

### Discuss

What would you track to see if lower local confidence suddenly doubles vendor spend?

<details>
<summary>Reviewer guide · open after the exercise</summary>

Run the tests and try new inputs. Award each row only when all its checks pass. For a baseline review, omit the fifth row (85 possible points). If the discussion is unavailable, subtract 10 more from the maximum.

| Points | What to check |
|---:|---|
| 25 | The local model is consulted first. Only unresolved descriptions reach the paid provider. |
| 20 | A timeout or empty result spends one unit. Exceeding the budget is impossible. |
| 15 | Repeated rows reuse the entire outcome within a statement. A later statement starts fresh. |
| 15 | Tests distinguish missing answers, outages and exhausted budgets and assert both call lists. |
| 15 | Verified names bypass both clients and leave the budget available for later rows. |
| 10 | The answer to the discussion question uses a concrete example and explains its impact. |

</details>
