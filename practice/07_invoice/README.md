# 07 · Two invoices claim the same payment

A bookkeeper imports invoices and bank payments. Two invoices look like they were paid by the same wire transfer. Linking both to that wire would make an unpaid bill disappear.

Write `reconcile` to return the invoice IDs the app can safely mark paid and the payment ID for each. Ask what counts as a convincing match and what to do when the evidence is tied.

Open [client.py](client.py) for the supplied types and model behavior. Work in [policy.py](policy.py) and [test_policy.py](test_policy.py). Run `python3 -m unittest -v` from this directory.

<details>
<summary>Interviewer answers · open after asking your questions</summary>

Each invoice ID is unique. Its list names the payments that might cover it. One payment can settle only one invoice. Score each distinct listed pair once with `predict(invoice_id, payment_id)`. The client returns an integer from 0 to 100. It has no data for unlisted pairs.

Accept a pair only if it scores at least 80 **and** each side prefers the other over every alternative. A tie for the highest score on either side prevents that match. Evaluate all preferences against the same original list. Return a dictionary from invoice ID to payment ID. Omit unresolved invoices.

| Invoice | Wire | Check |
|---|---:|---:|
| Rent | 92 | 85 |
| Supplies | 98 | No candidate |

Both invoices rank the wire first. Supplies has the stronger claim to it. Rent prefers the wire over the check, so the first pass returns only `{"supplies": "wire"}`. An invoice with no candidates stays unresolved.

Show with tests that reversing the invoices does not change the matches. Include a tie between two invoices for the same payment.

</details>

<details>
<summary>Change request · open after the first version works</summary>

When `repeat=True`, the bookkeeper wants another pass after confirmed pairs are removed. Reconsider the remaining pairs together until a pass confirms nothing. The example now returns `{"supplies": "wire", "rent": "check"}`. Keep `repeat=False` as the default. Do not call the model again, even if a pair survives several passes.

</details>

### Discuss

Why might the bookkeeper prefer a few unresolved invoices to a larger set of less certain matches?

<details>
<summary>Reviewer guide · open after the exercise</summary>

Run the tests and try new inputs. Award each row only when all its checks pass. For a baseline review, omit the fifth row (85 possible points). If the discussion is unavailable, subtract 10 more from the maximum.

| Points | What to check |
|---:|---|
| 25 | The strongest candidate must be unique in both directions. A payment cannot be reused. |
| 20 | Ties and low scores stay unresolved. A score of exactly 80 qualifies. |
| 15 | Inputs can be reversed or contain duplicate candidates without changing the outcome or repeating calls. |
| 15 | Tests include competition on the payment side, reordered inputs and an empty shortlist. |
| 15 | Repeated passes resolve newly available matches, stop on ties and reuse scores. |
| 10 | The answer to the discussion question uses a concrete example and explains its impact. |

</details>
