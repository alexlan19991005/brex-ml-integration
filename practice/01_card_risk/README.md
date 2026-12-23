# 01 · Card authorization

A corporate card purchase is waiting for authorization. Choose approve, challenge or decline.

**60 minutes · Python 3.10+ · standard library only.** Work inside this folder. Read client.py, implement policy.py and add cases in test_policy.py. Run `python3 -m unittest -v`. The two starter tests intentionally fail until you implement decide. No training, network access or real customer data.

## 0–8 min · Clarify

Before opening the contract, explain what information you would ask the interviewer for. Identify the decision unit, the meaning of the model output and the cost of a bad decision.

<details>
<summary>8–35 min · Interviewer answers and exact contract</summary>

`decide(item: Purchase, client: ModelClient) -> Decision`

Positive purchase amount. A frozen card bypasses scoring and returns Decision("decline", "frozen"). Otherwise predict returns fraud probability p. Minimize expected cost in cents. Approval loses the full purchase amount on fraud only. Decline costs 800 only on legitimate purchases. A challenge costs 100 on every attempt and stops 80% of fraud, with the remaining fraud losing the full amount. No other costs. Prefer decline, then challenge, then approve on equal cost. Return the chosen action with "cost". A service failure or invalid score yields "challenge" with "offline" or "invalid" respectively.

Use the supplied frozen data classes. Inputs satisfy the stated domain unless a rule explicitly says otherwise. All scores represent probabilities and must be finite and in [0, 1]. Score types follow the client annotations. Use decimal arithmetic from string representations when comparing fractional amounts or probabilities. Dollar examples use USD. Integer money fields are cents unless explicitly labeled otherwise.

Only call predict on eligible items, once each in input order, with no retries. Catch TimeoutError and ModelUnavailable only. Unexpected exceptions must propagate. ReplayClient records calls and raises KeyError for missing fixtures, so an empty mapping can verify a bypass. Use exact lowercase reason strings given here. Do not mutate inputs.

</details>

## 35–45 min · Tests

Keep both starter tests. Add at least four focused tests including a boundary and a failure. Assert exact outputs and model calls. Use ReplayClient or a fake. A passing starter suite alone is insufficient.

<details>
<summary>45–55 min · Change request (required for full credit)</summary>

For purchases at or above 100000 cents, exclude approve from the allowed actions and use reason "restricted" for valid scored decisions. Frozen cards and failure handling keep priority.

</details>

## 55–60 min · Debrief

How would you measure customer friction and estimate fraud missed by approval? Include a short answer in NOTES.md or provide it verbally to the reviewer.

## Independent grader · 100 points

Review only this folder. Read both disclosures. Run the tests here, then check the following independently with fresh fixtures. Do not edit the submission. Each numbered criterion is worth 15 points. Award 5 per correct example or behavior separated by a vertical bar. Apply the change request unless evaluating an explicitly marked baseline. For a baseline, omit criterion 5 and report out of 85. Do not assume undocumented production requirements.

1. 10000 cents at p=.001 approves | p=.1 challenges | p=.9 declines.
2. 1000 cents at p=.125 challenges on tie | frozen bypasses | p=1 declines.
3. NaN gives invalid | timeout gives offline | unavailable gives offline.
4. One prediction on success | no retry on failure | KeyError propagates.
5. 99999 at p=0 approves | 100000 at p=0 challenges | frozen overrides restriction.

6. Candidate tests (15) · 5 for boundary coverage, 5 for failure handling, 5 for call assertions on new cases.
7. Debrief (10) · 5 for a concrete risk and 5 for a measurable check or mitigation. Mark unavailable discussion as unassessed and report the assessed denominator.

Report the score by criterion, smallest reproducible failing inputs, expected versus actual results and one prioritized improvement. Separate observed failures from untested concerns. Do not supply a full solution unless requested.
