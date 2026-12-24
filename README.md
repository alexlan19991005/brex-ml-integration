# Brex ML Integration Practice

An employee submits a \$10 lunch and a \$200 hotel bill. The model says each has a 3% chance of breaking company policy. Should finance review both, just one, or neither?

That's the first of nine independent, 60-minute Python exercises. Each gives you a working model. You write the function that decides what happens next.

**Python 3.10+ · Standard library only · Synthetic data**  
These are original practice exercises. The scenarios and policies are fictional.

<a name="eight-more-independent-ml-integration-mocks"></a>

## Choose a mock

| # | Area | Exercise | Decision to implement |
|---|---|---|---|
| 00 | Expense automation | [Expense routing](#00-expense-routing) | Approve an expense or send it to a reviewer. |
| 01 | Risk | [Card authorization](practice/01_card_risk/README.md) | Compare the cost of approving, challenging or declining a purchase. |
| 02 | Risk | [Fraud review queue](practice/02_review_queue/README.md) | Choose which transfers investigators should review with limited capacity. |
| 03 | Underwriting | [Credit limit offers](practice/03_limit_offer/README.md) | Choose a profitable limit when default risk varies by offer. |
| 04 | Underwriting | [Credit renewal](practice/04_renewal/README.md) | Decide whether to cut a limit using current and prior risk readings. |
| 05 | Autofill | [Category autofill](practice/05_category/README.md) | Suggest a category or leave the field blank when candidates are too close. |
| 06 | Autofill | [Receipt autofill](practice/06_receipt/README.md) | Fill reliable receipt fields while preserving user edits. |
| 07 | Expense automation | [Duplicate invoices](practice/07_invoice/README.md) | Combine pairwise matches into one payment decision. |
| 08 | Expense automation | [Expense audit sampling](practice/08_audit/README.md) | Route risky claims and draw a reproducible audit sample. |

**First session?** Start with 00 in the repository root. For a short tour of all four areas, continue with 01, 03 and 05.

## Run one exercise

Open the selected README and work in its directory. For example, from the repository root, run mock 01 with

```sh
cd practice/01_card_risk
python3 -m unittest -v
```

For **01–08**, the starter tests initially raise `NotImplementedError`. For **00**, stay in the root and remove the `@unittest.skip` decorator from [test_policy.py](test_policy.py) to activate the two policy tests. Run `python3 demo.py` to inspect the sample inputs and predictions. Running tests at the root does not run the eight subfolders.

## Use the 60 minutes

| Minutes | What to do |
|---|---|
| 0–8 | Read `client.py`. Ask what the score means, what mistakes cost and what happens if the service fails. |
| 8–15 | Open the interviewer disclosure. Work through two examples by hand and explain your assumptions. |
| 15–35 | Implement `decide` in `policy.py`. Preserve the supplied interface. |
| 35–45 | Extend `test_policy.py`. Check boundaries, failures and how often the model is called. |
| 45–55 | Open the change request. Update the policy and rerun the tests. |
| 55–60 | Answer the debrief aloud or in `NOTES.md`. Name one production risk and how you would detect it. |

<details>
<summary>How to request an independent review</summary>

Give the reviewer repository access or a copy of the exercise, then paste this prompt with the folder and commit filled in. Use `baseline` if you stopped before the change request.

```text
Review <folder> at <commit SHA>. Stage = <baseline or full>.
Read the exercise README and use its rubric. For 00, use only the root
exercise and root Python files. Do not modify my submission.
Run the tests from the exercise directory and check fresh inputs independently.
If you cannot run code, label your review as static and do not claim test results.
Report points by criterion and the assessed denominator. For each failure,
give the smallest reproducing input, expected result and actual result.
Separate confirmed defects from open questions. End with one priority fix.
Do not write a replacement solution.
```

</details>

## 00 Expense routing

**Files** · [Client](client.py) · [Policy](policy.py) · [Tests](test_policy.py) · [Demo](demo.py)

Finance currently checks every expense by hand. A review costs the same whether the employee bought lunch or paid for a hotel. If finance approves an expense that breaks company policy, it loses the entire amount.

Implement `decide` in `policy.py`. For each expense, choose whether to approve it automatically or send it to a reviewer. Before opening the rules, ask what each option costs and what happens when the model is unavailable.

<details>
<summary>Interviewer disclosure · open after clarification</summary>

Call `client.predict(expense)` once. A score of 0.03 means that about three out of every hundred similar expenses violate policy. The amount is always greater than zero. For example, `Expense("lunch", 1000)` represents a \$10 lunch because the app stores amounts in cents.

A human review costs \$4 and catches every violation. Automatic approval costs \$0.50 plus the full amount if the expense violates policy. Choose the lower expected cost. Review ties. Compare before rounding, using `Decimal(str(score))` for precision.

| Expense | Expected cost of automatic approval | Human review | Return action |
|---|---|---|---|
| Lunch | \$0.50 + 3% × \$10 = \$0.80 | \$4 | `Action.APPROVE` |
| Hotel | \$0.50 + 3% × \$200 = \$6.50 | \$4 | `Action.REVIEW` |

Return a `Decision` with the action and a stable, nonempty reason. Use distinct reasons for a cost comparison, a failed call and an invalid score. Send the expense to review if the call raises `TimeoutError` or `ModelUnavailable`, or if the score is nonfinite or outside 0 through 1. Never retry. Let other exceptions reach the caller.

</details>

<details>
<summary>Change request · open at minute 45</summary>

Effective immediately, expenses of $500 or more require review without a model call. Give this rule its own reason. Show how you know the client was never called. Test both sides of the cutoff. Discuss how to support different limits per company.

</details>

### Debrief

Can a reviewer reproduce a decision from your logs without seeing sensitive expense details? What if the model times out on 20% of requests? How would you estimate the violation rate among auto-approved expenses? Record one improvement before repeating the mock.

<details>
<summary>Scoring guide for the reviewer · 100 points</summary>

Award 5 points per check separated by a vertical bar. Amounts in this table are dollars. The client receives integer cents. For a baseline submission omit criterion 5 and score out of 85. If the debrief is unavailable, mark it unassessed and subtract 10 from the denominator.

| Criterion | Points | Checks |
|---|---:|---|
| 1. Economics | 15 | $10 at 3% approves \| $200 at 3% goes to review \| $100 at 3.5% goes to review |
| 2. Precision | 15 | $100 at 3.499% approves \| $100 at 3.501% goes to review \| $3 at 100% approves |
| 3. Failure handling | 15 | Timeout routes to review \| unavailable service routes to review \| unexpected exceptions propagate |
| 4. Validation | 15 | Nonfinite scores route to review \| negative and above-one scores route to review \| distinct reasons for invalid scores, service failures and cost decisions |
| 5. Change request | 15 | $499.99 at 0% approves after one call \| $500 bypasses scoring and goes to review \| above $500 bypasses scoring with a dedicated review reason |
| 6. Candidate tests | 15 | Boundary coverage \| failure coverage \| call counts including no retries |
| 7. Debrief | 10 | Concrete production risk \| measurable check or mitigation |

</details>
