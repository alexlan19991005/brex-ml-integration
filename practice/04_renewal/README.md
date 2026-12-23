# 04 · Credit renewal

Review a business account each morning. Use consecutive risk observations to avoid unnecessary credit limit changes.

**60 minutes · Python 3.10+ · standard library only.** Work inside this folder. Read client.py, implement policy.py and add cases in test_policy.py. Run `python3 -m unittest -v`. The two starter tests intentionally fail until you implement decide. No training, network access or real customer data.

## 0–8 min · Clarify

Before opening the contract, explain what information you would ask the interviewer for. Identify the decision unit, the meaning of the model output and the cost of a bad decision.

<details>
<summary>8–35 min · Interviewer answers and exact contract</summary>

`decide(item: Account, client: ModelClient) -> Decision`

All monetary fields are cents. Current limit is positive and divisible by 10, balance is nonnegative and <= limit. age_days measures input data age. If older than 7 days, keep limit with "stale" without scoring. Otherwise predict current 30-day default probability. On service failure keep with "offline", on invalid score keep with "invalid". If both current and prior probabilities are >= .08, cut the existing limit by 20%, never below balance. Use "cut" if the limit falls, "hold" otherwise. A missing or invalid prior cannot establish two consecutive observations. All other cases keep with "hold".

Use the supplied frozen data classes. Inputs satisfy the stated domain unless a rule explicitly says otherwise. All scores represent probabilities and must be finite and in [0, 1]. Score types follow the client annotations. Use decimal arithmetic from string representations when comparing fractional amounts or probabilities. Dollar examples use USD. Integer money fields are cents unless explicitly labeled otherwise.

Only call predict on eligible items, once each in input order, with no retries. Catch TimeoutError and ModelUnavailable only. Unexpected exceptions must propagate. ReplayClient records calls and raises KeyError for missing fixtures, so an empty mapping can verify a bypass. Use exact lowercase reason strings given here. Do not mutate inputs.

</details>

## 35–45 min · Tests

Keep both starter tests. Add at least four focused tests including a boundary and a failure. Assert exact outputs and model calls. Use ReplayClient or a fake. A passing starter suite alone is insufficient.

<details>
<summary>45–55 min · Change request (required for full credit)</summary>

A valid current probability >= .20 triggers an immediate 50% reduction regardless of prior, subject to the same balance floor. Use "urgent" if reduced, otherwise "hold". Keep freshness and failure precedence.

</details>

## 55–60 min · Debrief

How would you detect excessive limit changes and distinguish data outages from genuine risk changes? Include a short answer in NOTES.md or provide it verbally to the reviewer.

## Independent grader · 100 points

Review only this folder. Read both disclosures. Run the tests here, then check the following independently with fresh fixtures. Do not edit the submission. Each numbered criterion is worth 15 points. Award 5 per correct example or behavior separated by a vertical bar. Apply the change request unless evaluating an explicitly marked baseline. For a baseline, omit criterion 5 and report out of 85. Do not assume undocumented production requirements.

1. Age 7 scored | age 8 bypassed | stale beats urgent.
2. Two .08 readings cut 20% | .079 prior holds at .08 current | missing prior holds at .08.
3. Balance floor binds | fully drawn holds | invalid prior cannot trigger normal cut.
4. Timeout keeps limit | NaN current invalid | unavailable gives offline.
5. Exactly .20 halves without prior | urgent overrides normal cut | urgent respects balance floor.

6. Candidate tests (15) · 5 for boundary coverage, 5 for failure handling, 5 for call assertions on new cases.
7. Debrief (10) · 5 for a concrete risk and 5 for a measurable check or mitigation. Mark unavailable discussion as unassessed and report the assessed denominator.

Report the score by criterion, smallest reproducible failing inputs, expected versus actual results and one prioritized improvement. Separate observed failures from untested concerns. Do not supply a full solution unless requested.
