# 02 · Fraud review queue

Investigators can inspect only K transfers. Return an ordered tuple of selected transfer IDs.

**60 minutes · Python 3.10+ · standard library only.** Work inside this folder. Read client.py, implement policy.py and add cases in test_policy.py. Run `python3 -m unittest -v`. The two starter tests intentionally fail until you implement decide. No training, network access or real customer data.

## 0–8 min · Clarify

Before opening the contract, explain what information you would ask the interviewer for. Identify the decision unit, the meaning of the model output and the cost of a bad decision.

<details>
<summary>8–35 min · Interviewer answers and exact contract</summary>

`decide(items: list[Transfer], k: int, client: ModelClient) -> tuple[str, ...]`

Unique IDs, positive amounts, k >= 0. Recovered transfers need no review. With zero capacity return () without scoring. For all other eligible transfers predict fraud probability p. Review prevents 80% of fraudulent dollars and costs 200 cents regardless of outcome. Select up to k strictly positive expected net savings in descending savings order. Break ties by ascending ID. Exclude a failed or invalid prediction and continue processing. Never pad the queue.

Use the supplied frozen data classes. Inputs satisfy the stated domain unless a rule explicitly says otherwise. All scores represent probabilities and must be finite and in [0, 1]. Score types follow the client annotations. Use decimal arithmetic from string representations when comparing fractional amounts or probabilities. Dollar examples use USD. Integer money fields are cents unless explicitly labeled otherwise.

Only call predict on eligible items, once each in input order, with no retries. Catch TimeoutError and ModelUnavailable only. Unexpected exceptions must propagate. ReplayClient records calls and raises KeyError for missing fixtures, so an empty mapping can verify a bypass. Use exact lowercase reason strings given here. Do not mutate inputs.

</details>

## 35–45 min · Tests

Keep both starter tests. Add at least four focused tests including a boundary and a failure. Assert exact outputs and model calls. Use ReplayClient or a fake. A passing starter suite alone is insufficient.

<details>
<summary>45–55 min · Change request (required for full credit)</summary>

Reserve one of the k slots for the largest unscored exposure among failed or invalid eligible predictions of at least 50000 cents. Tie by ascending ID. Put it first, then fill remaining slots as before. Other failures remain excluded.

</details>

## 55–60 min · Debrief

What review yield and unreviewed-loss metrics would you track as staffing changes? Include a short answer in NOTES.md or provide it verbally to the reviewer.

## Independent grader · 100 points

Review only this folder. Read both disclosures. Run the tests here, then check the following independently with fresh fixtures. Do not edit the submission. Each numbered criterion is worth 15 points. Award 5 per correct example or behavior separated by a vertical bar. Apply the change request unless evaluating an explicitly marked baseline. For a baseline, omit criterion 5 and report out of 85. Do not assume undocumented production requirements.

1. Empty input returns () | recovered bypasses | zero k bypasses.
2. 1000 at .25 excluded | 1000 at .251 included | 5000 at .2 outranks 1000 at .5.
3. Equal savings sort by ID | k caps length | excess capacity stays unused.
4. Small timeout excluded | invalid score does not stop batch | only one call per eligible item.
5. Failure at 50000 reserved | largest failure first even above higher scored savings | at most one reserved slot including ties.

6. Candidate tests (15) · 5 for boundary coverage, 5 for failure handling, 5 for call assertions on new cases.
7. Debrief (10) · 5 for a concrete risk and 5 for a measurable check or mitigation. Mark unavailable discussion as unassessed and report the assessed denominator.

Report the score by criterion, smallest reproducible failing inputs, expected versus actual results and one prioritized improvement. Separate observed failures from untested concerns. Do not supply a full solution unless requested.
