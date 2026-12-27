# 05 · Should the app fill in the expense category?

An employee pays for lunch with a company card. The model gives Restaurant a 45% chance and Coffee Shop a 30% chance. The employee's company records both as **Meals**. How confident should the app be that Meals is the right choice?

Write `recommend` in [autofill.py](autofill.py). The app can fill in one account, show a short list for the employee to choose from, or leave the field blank.

Read [client.py](client.py) and [test_autofill.py](test_autofill.py). Before opening the rules, ask whether labels can overlap and what the app should do with a label that the company doesn't use.

<details>
<summary>What the interviewer tells you</summary>

### How the model describes lunch

Each expense has exactly one true label. Call `client.predict(expense_id)` once. Each prediction gives the probability of one possible label in basis points. For example, 4,500 basis points means 45%.

| Model label | Probability | Account at this company |
|---|---:|---|
| restaurant | 45% | Meals |
| coffee | 30% | Meals |
| grocery | 15% | Office Supplies |
| travel | 10% | Travel |

Match each label exactly to a key in `account_by_label`. The value is the company's account name. Meals has a 75% chance because either of the first two labels would put the expense there. Office Supplies comes second at 15%. Meals leads by 60 percentage points.

If a label has no mapping, leave its probability unassigned. For example, if only `coffee` maps to an account, that account still has just 30%.

### What the employee sees

Rank distinct accounts that have positive probability. For ties, sort account names in ascending Python string order. If only one account qualifies, use zero for the second probability.

| When to use it | What to return |
|---|---|
| The leader has at least 65% and leads by at least 40 percentage points. | Use `"fill"` with the leading account only. |
| The leader has at least 40% but does not qualify for automatic entry. | Use `"suggest"` with up to two accounts, best first. |
| No account reaches 40%. | Return `Recommendation("blank", ())`. |

For lunch, return `Recommendation("fill", ("Meals",))`. With a 65% versus 35% split, the lead is only 30 points. Show both choices instead.

### When a prediction is unusable

Return a blank recommendation if the call times out, a label repeats, a probability is negative or the total differs from 10,000. Check the whole response, including unmapped labels. All probabilities are integers. Let unexpected exceptions reach the caller.

Run `python3 -m unittest -v` here. Add tests for a tie, an invalid response and a timeout. Check what happens when another company maps the same labels differently.

</details>

<details>
<summary>Change request · some accounts need confirmation</summary>

Finance now supplies a set of account names in `sensitive_accounts`. If the winner is sensitive, the employee must confirm it. Turn a fill into a suggestion using the usual ranked list. Keep the winner on the list. If it is the only account, show a single suggestion. Leave other results unchanged.

</details>

### Discuss

Employees rarely change a prefilled expense. How would you check whether the account was correct or the employee simply accepted the default?

<details>
<summary>Reviewer guide · 100 points</summary>

| Points | What to verify |
|---:|---|
| 25 | Several labels can support one account. Unmapped probability stays unassigned. |
| 20 | Test both sides of the confidence and lead thresholds. Check ties and a single account. |
| 15 | Malformed responses and timeouts leave the form blank. The app makes one call. |
| 15 | New tests cover a different company, a tie and failures. |
| 15 | A sensitive winner requires confirmation and remains visible. |
| 10 | The candidate explains how to measure accuracy independently of acceptance. |

For a baseline review, omit the change request and score out of 85.

</details>
