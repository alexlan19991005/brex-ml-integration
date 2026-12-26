# 05 · Which accounts should appear in the dropdown?

A bookkeeper is sorting travel expenses. The model distinguishes taxis from trains, but the company records both under Transit. Hotel stays go under Lodging. Which two accounts should the app suggest, and what probability should each display?

Implement `suggest_accounts`. Ask whether two labels can both describe the same expense and what to show when the company has no account for a label.

Open [client.py](client.py) for the supplied types and model behavior. Work in [policy.py](policy.py) and [test_policy.py](test_policy.py). Run `python3 -m unittest -v` from this directory.

<details>
<summary>Interviewer answers · open after asking your questions</summary>

Each expense has exactly one true label. A prediction lists mutually exclusive possibilities. The model uses basis points, so 4,500 means 45%. The scores in a nonempty response must total 10,000.

The caller supplies one company's mapping from model labels to account names. Matches are exact. Return up to two distinct accounts, highest probability first. Break ties by account name in ascending Python string order. Leave out accounts with zero probability. Do not change the mapping.

| Model label | Probability | Company's account |
|---|---:|---|
| hotel | 45% | Lodging |
| rail | 30% | Transit |
| taxi | 25% | Transit |

The dropdown should show **Transit 55%** followed by **Lodging 45%**. If the company has no taxi account mapping, show Lodging 45% and Transit 30%. Leave the remaining 25% unassigned.

If there are no available accounts, return `[]` without a model call. Otherwise call `predict(expense_id)` once. Return `[]` for an empty response. For a nonempty response, raise `ValueError` for any repeated label, negative score or incorrect total, including problems in unmapped labels. All scores are integers. Let unexpected client errors surface.

Add a test using the same predictions for two companies with different ledgers. Include a malformed response in a separate test.

</details>

<details>
<summary>Change request · open after the first version works</summary>

Some accounts have closed. The caller now passes `closed_accounts`. Never show those accounts or redistribute their probability. If closing an account removes the leader, the next eligible account moves up. If all mapped accounts are closed, skip prediction. Test both cases.

</details>

### Discuss

How would the calculation change if the model could tag a single purchase with several labels at once?

<details>
<summary>Reviewer guide · open after the exercise</summary>

Run the tests and try new inputs. Award each row only when all its checks pass. For a baseline review, omit the fifth row (85 possible points). If the discussion is unavailable, subtract 10 more from the maximum.

| Points | What to check |
|---:|---|
| 25 | Two weaker labels mapped to the same account can beat a stronger single label. |
| 20 | Each company gets its own ranking. Ties, zero scores and a third account behave as specified. |
| 15 | Missing mappings leave the displayed scores unchanged. Malformed responses are rejected in full. |
| 15 | New tests check a second ledger and a corrupt response, including call counts. |
| 15 | Closing a leading account promotes the next eligible result. Closing all skips the call. |
| 10 | The answer to the discussion question uses a concrete example and explains its impact. |

</details>
