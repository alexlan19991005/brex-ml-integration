# ML Integration Practice

An original 60-minute Python mock interview for Brex preparation. All data is synthetic. No network, credentials, training, or dependencies required.

[Browse the eight additional mocks](#eight-more-independent-ml-integration-mocks)

## Round 1 · Expense routing

A finance team manually reviews employee expenses. A model already scores each expense. Implement `decide` in `policy.py` to automatically approve low-risk expenses and route the rest to a reviewer. Explain your reasoning as you work.

Run from the repository root with Python 3.10+.

```sh
python3 -m unittest discover -v
python3 demo.py
```

Initially the client smoke test passes and two policy tests are skipped. Remove the skip decorator when you start implementing. The demo prints scores until you implement the policy.

| Minutes | Task |
| --- | --- |
| 0–8 | Read the client and types. Ask the interviewer what the score means, what mistakes cost, and what happens during outages. |
| 8–15 | Open the first disclosure below. Work through two decisions by hand. Explain your assumptions. |
| 15–35 | Implement the policy. Keep the public interface intact. |
| 35–45 | Add tests with a fake client. Cover a boundary, a service failure and an invalid score. |
| 45–55 | Open the change request and adapt your implementation. |
| 55–60 | Explain rollout, monitoring, and one risk that cannot be measured from approvals alone. |

<details>
<summary>Interviewer disclosure · open after clarification</summary>

The score is a calibrated probability of a policy violation. A reviewer catches all violations for a flat 400 cents per expense. Auto-approval costs 50 cents plus the full expense amount if a violation occurs. Minimize expected cost per expense. Send ties to review. Amounts are positive USD cents. Compare costs before rounding. Decimal(str(score)) is acceptable for decimal arithmetic.

A timeout, unavailable client or score outside the finite interval [0, 1] must result in review. Do not retry. Distinguish model failure, invalid score and cost-based routing in the reason string. Let unexpected programming errors surface. Call the client at most once per expense.

</details>

<details>
<summary>Change request · open at minute 45</summary>

Effective immediately, expenses of $500 or more require review without a model call. Give this rule its own reason. Show how you know the client was never called. Test both sides of the cutoff. Discuss how to support different limits per company.

</details>

## Debrief

Can a reviewer reproduce a decision from your logs without seeing sensitive expense details? What if the model times out on 20% of requests? How would you estimate the violation rate among auto-approved expenses? Record one improvement before repeating the mock.

## Eight more independent ML Integration mocks

Each folder is a standalone 60-minute interview with an offline Python client, starter tests, a change request and a grading rubric. Use Python 3.10+ from inside the chosen folder. The original exercise remains at the repository root. All policies and examples are fictional.

| Mock | Focus |
|---|---|
| [01 · Card authorization](practice/01_card_risk/README.md) | Three-way expected cost |
| [02 · Fraud review queue](practice/02_review_queue/README.md) | Batch triage under capacity |
| [03 · Credit limit offers](practice/03_limit_offer/README.md) | Candidate-specific underwriting |
| [04 · Credit renewal](practice/04_renewal/README.md) | Freshness and hysteresis |
| [05 · Category autofill](practice/05_category/README.md) | Ranking with abstention |
| [06 · Receipt autofill](practice/06_receipt/README.md) | Field-level confidence |
| [07 · Duplicate invoices](practice/07_invoice/README.md) | Pairwise scoring |
| [08 · Expense audit sampling](practice/08_audit/README.md) | Reproducible quality control |
