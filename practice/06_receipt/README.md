# 06 · The employee edited the receipt while the photo was processing

An employee uploads a receipt. Before the app reads the photo, she types a merchant name and then clears it. The merchant box looks empty again. Should the app put the name back?

Write `build_patch` to return only the changes the app may safely apply. Ask how the form records edits and whether a bad reading should prevent other fields from filling in.

Open [client.py](client.py) for the supplied types and model behavior. Work in [policy.py](policy.py) and [test_policy.py](test_policy.py). Run `python3 -m unittest -v` from this directory.

<details>
<summary>Interviewer answers · open after asking your questions</summary>

The two snapshots always contain `merchant`, `currency` and `total`. Each field has its own revision number. Every edit increments that number, even if the user restores the original text.

| Field | At upload | Now | Reader suggests | Include in patch? |
|---|---|---|---|---|
| merchant | blank, rev 0 | blank, rev 2 | Cafe | No. The employee cleared it. |
| currency | USD, rev 1 | USD, rev 1 | CAD | No. It already has a value. |
| total | blank, rev 0 | blank, rev 0 | 7.50 at 98% | Yes. It is still untouched. |

Return `{"total": "7.50"}` for this example. Leave both snapshots intact. Only an unchanged revision with empty text (`""`) in both snapshots is eligible. Skip the reader if no fields qualify. Otherwise fetch the image readings once with `predict(image_id)`.

Trim each reading's text and ignore unknown fields or confidence outside [0, 1], including NaN. The reader can supply alternatives. Use the highest confidence **valid** value for each eligible field. Keep the first valid reading on a tie.

- Merchant needs at least 0.80 confidence and nonempty text.
- Currency needs at least 0.95 and exactly `USD` or `CAD`.
- Total needs at least 0.98 and a positive amount written with ASCII digits, a period and exactly two decimal places. Require at least one digit before the period. Preserve the trimmed string.

The starter test covers a cleared merchant. Add a case where the employee changes the total while the reader is working. Check that a good merchant suggestion still appears. Include a test just below a confidence threshold.

</details>

<details>
<summary>Change request · open after the first version works</summary>

The app must know the currency before adding a total. Accept a total when the current currency is exactly USD or CAD, or when the patch itself adds a valid currency. Readings can arrive in either order. A user who cleared the currency has blocked autofill for it. Show what happens to the total and merchant in that case.

</details>

### Discuss

A user could edit the form again after you return the patch. Where would you check the revision before saving it?

<details>
<summary>Reviewer guide · open after the exercise</summary>

Run the tests and try new inputs. Award each row only when all its checks pass. For a baseline review, omit the fifth row (85 possible points). If the discussion is unavailable, subtract 10 more from the maximum.

| Points | What to check |
|---:|---|
| 25 | A changed revision blocks a suggestion even when both texts are blank. Existing text survives. |
| 20 | Each field obeys its own format and confidence rules. Invalid alternatives do not hide valid ones. |
| 15 | The patch contains only new values. Both snapshots survive and a completed form skips prediction. |
| 15 | Tests cover an edit during processing, an invalid value and a confidence boundary. |
| 15 | Totals require a usable currency regardless of reading order. A merchant can still be filled alone. |
| 10 | The answer to the discussion question uses a concrete example and explains its impact. |

</details>
