# Brex ML Integration Practice

Practice connecting an existing ML model to a Python application. Each of these 16 independent exercises fits a 60-minute mock interview. The model clients run locally using sample responses. You can focus on the code around the model, from preparing its inputs to checking what the customer sees.

Use Python 3.10 or later. The exercises need only the standard library. These are original practice problems with synthetic data and fictional policies.

**Already finished 01–04?** Try [08](practice/08_audit/README.md) to debug a running application, [10](practice/10_velocity/README.md) to build model inputs and [14](practice/14_alerts/README.md) to handle events over time. Each starts from a different kind of code.

<a name="eight-more-independent-ml-integration-mocks"></a>
<a name="choose-a-mock"></a>
<a name="choose-an-exercise"></a>

## Choose what to practice

| Exercise | What you'll do |
|---|---|
| [00 · Expense routing](#00-expense-routing) | Compare the cost of automatic approval with manual review. |
| [01 · Card authorization](practice/01_card_risk/README.md) | Approve, verify or decline a purchase. Handle ties and service failures. |
| [02 · Fraud review queue](practice/02_review_queue/README.md) | Use limited investigation slots where they save the most money. |
| [03 · Credit offers](practice/03_limit_offer/README.md) | Compare the profit of several limits under a lender's risk rules. |
| [04 · Credit renewal](practice/04_renewal/README.md) | Use consecutive risk estimates to update a company's credit limit. |
| [05 · Account suggestions](practice/05_category/README.md) | Combine taxi and train probabilities when both map to the same account. |
| [06 · Receipt edits](practice/06_receipt/README.md) | Fill a receipt without undoing edits made while the model was running. |
| [07 · Invoice matching](practice/07_invoice/README.md) | Resolve competing matches without using one payment twice. |
| [08 · Audit incident](practice/08_audit/README.md) | Reproduce three customer complaints and fix a report that drops rows. |
| [09 · Batch predictions](practice/09_batch/README.md) | Reassemble incomplete, out-of-order replies and retry missing vendors. |
| [10 · Checkout history](practice/10_velocity/README.md) | Calculate the previous ten minutes of activity without using future data. |
| [11 · Model migration](practice/11_migration/README.md) | Compare old and new prediction formats while keeping the live prediction intact. |
| [12 · Fraud replay](practice/12_replay/README.md) | Compare review workloads and missed fraud once enough time has passed to confirm losses. |
| [13 · Merchant lookup](practice/13_cascade/README.md) | Coordinate two providers and account for every paid call. |
| [14 · Cash alerts](practice/14_alerts/README.md) | Track a shortfall across updates, duplicate deliveries and restarts. |
| [15 · Cache review](practice/15_cache/README.md) | Write tests that expose a regression even though the current suite passes. |

## Run one exercise

For **01–15**, follow the link above and work inside that exercise's folder. For example, run these commands from the repository root to reproduce the audit incident.

```sh
cd practice/08_audit
python3 -m unittest -v
```

Each folder has its own `client.py` and tests. Run one folder at a time. Running tests at the repository root checks only exercise 00.

| Starting point | What to expect |
|---|---|
| 00 | Stay in the root. Run `python3 demo.py` and remove `@unittest.skip` in [test_policy.py](test_policy.py) to activate the decision tests. |
| 01–04 | These folders already contain implementations. Read the prompt first if you want to attempt them independently. |
| 05–07 and 09–14 | Starter tests reach `NotImplementedError` until you implement the requested function or method. |
| 08 | Two tests fail and one passes. Add a test for the third complaint. |
| 15 | The supplied test passes. Write tests that reproduce the reported problems before repairing the code. |

## Run a 60-minute mock

Take the first few minutes to read the code and ask the interviewer what you need to know. If you are practicing alone, say the questions aloud before opening the interviewer answers. Walk through one example by hand.

Spend most of the hour implementing the task and testing it. Around minute 45, open the change request. Use the last five minutes to explain what could go wrong in production and how you would notice. Leave the scoring guide closed until you finish.

<details>
<summary>How to request an independent review</summary>

Give the reviewer repository access or a copy of the exercise, then paste this prompt with the folder and commit filled in. Use `baseline` if you stopped before the change request.

```text
Review <folder> at <commit SHA>. Stage = <baseline or full>.
Read the exercise README and use its rubric. For 00, use only the root
exercise and root Python files. Do not modify my submission.
Run the tests from the exercise directory and check fresh inputs independently.
If you cannot run code, label your review as static and do not claim test results.
Report points by criterion and the maximum possible score. For each failure,
give the smallest reproducing input, expected result and actual result.
Separate confirmed defects from open questions. End with one priority fix.
Do not write a replacement solution.
```

</details>

## 00 Expense routing

**Files** · [Client](client.py) · [Policy](policy.py) · [Tests](test_policy.py) · [Demo](demo.py)

An employee requests reimbursement for a \$10 lunch and a \$200 hotel stay. The model estimates that each has a 3% chance of violating company policy. Should finance review both expenses, just one, or neither?

Finance pays the same fee for every manual review. If it automatically approves an expense that violates policy, the company loses the full amount.

Implement `decide` in `policy.py`. For each expense, choose whether to approve it automatically or send it to a reviewer. Before opening the rules, ask what each option costs and what happens when the model is unavailable.

<details>
<summary>What the interviewer tells you · open after asking your questions</summary>

Call `client.predict(expense)` once. A score of 0.03 means that about three out of every hundred similar expenses violate policy. The amount is always greater than zero. For example, `Expense("lunch", 1000)` represents a \$10 lunch because the app stores amounts in cents.

A human review costs \$4 and catches every violation. Automatic approval costs \$0.50 plus the full amount if the expense violates policy. Choose the lower expected cost. If the costs are equal, send the expense to review. Compare before rounding, using `Decimal(str(score))` for precision.

| Expense | Expected cost of automatic approval | Human review | Return action |
|---|---|---|---|
| Lunch | \$0.50 + 3% × \$10 = \$0.80 | \$4 | `Action.APPROVE` |
| Hotel | \$0.50 + 3% × \$200 = \$6.50 | \$4 | `Action.REVIEW` |

Return a `Decision` with the action and a stable, nonempty reason. Use distinct reasons for a cost comparison, a failed call and an invalid score. Send the expense to review if the call raises `TimeoutError` or `ModelUnavailable`, or if the score is nonfinite or outside 0 through 1. Never retry. Let other exceptions reach the caller.

</details>

<details>
<summary>Change request · open at minute 45</summary>

Effective immediately, expenses of \$500 or more require review without a model call. Give this rule its own reason. Show how you know the client was never called. Test both sides of the cutoff. Discuss how to support different limits per company.

</details>

### Debrief

Can a reviewer reproduce a decision from your logs without seeing sensitive expense details? What if the model times out on 20% of requests? How would you estimate the violation rate among auto-approved expenses? Record one improvement before repeating the mock.

<details>
<summary>Scoring guide for the reviewer · 100 points</summary>

Award 5 points per check separated by a vertical bar. Amounts in this table are dollars. The client receives integer cents. For a baseline submission omit criterion 5 and score out of 85. If the debrief is unavailable, mark it unassessed and subtract 10 from the denominator.

| Criterion | Points | Checks |
|---|---:|---|
| 1. Economics | 15 | \$10 at 3% approves \| \$200 at 3% goes to review \| \$100 at 3.5% goes to review |
| 2. Precision | 15 | \$100 at 3.499% approves \| \$100 at 3.501% goes to review \| \$3 at 100% approves |
| 3. Failure handling | 15 | Timeout routes to review \| unavailable service routes to review \| unexpected exceptions propagate |
| 4. Validation | 15 | Nonfinite scores route to review \| negative and above-one scores route to review \| distinct reasons for invalid scores, service failures and cost decisions |
| 5. Change request | 15 | \$499.99 at 0% approves after one call \| \$500 bypasses scoring and goes to review \| above \$500 bypasses scoring with a dedicated review reason |
| 6. Candidate tests | 15 | Boundary coverage \| failure coverage \| call counts including no retries |
| 7. Debrief | 10 | Concrete production risk \| measurable check or mitigation |

</details>
