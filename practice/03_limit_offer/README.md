# 03 · Credit limit offers

A business requests a credit line. Choose one of several approved product sizes or make no offer.

**60 minutes · Python 3.10+ · standard library only.** Work inside this folder. Read client.py, implement policy.py and add cases in test_policy.py. Run `python3 -m unittest -v`. The two starter tests intentionally fail until you implement decide. No training, network access or real customer data.

## 0–8 min · Clarify

Before opening the contract, explain what information you would ask the interviewer for. Identify the decision unit, the meaning of the model output and the cost of a bad decision.

<details>
<summary>8–35 min · Interviewer answers and exact contract</summary>

`decide(item: Application, client: ModelClient) -> Decision`

requested is a positive cap in cents. A single prediction returns unique positive limit sizes with their own 90-day default probabilities. Do not extrapolate. Exclude sizes above the request, invalid probabilities and probabilities above 4%. For each remaining size, collect 3% of the limit on non-default, lose 60% of the limit on default, and pay a fixed 500 cents in either outcome. Choose the highest strictly positive expected profit. Break ties toward the smaller limit. Return its size with "offer". Return 0 with "none" if no size qualifies, including an empty tuple. On service failure return 0 with "offline".

Use the supplied frozen data classes. Inputs satisfy the stated domain unless a rule explicitly says otherwise. All scores represent probabilities and must be finite and in [0, 1]. Score types follow the client annotations. Use decimal arithmetic from string representations when comparing fractional amounts or probabilities. Dollar examples use USD. Integer money fields are cents unless explicitly labeled otherwise.

Only call predict on eligible items, once each in input order, with no retries. Catch TimeoutError and ModelUnavailable only. Unexpected exceptions must propagate. ReplayClient records calls and raises KeyError for missing fixtures, so an empty mapping can verify a bypass. Use exact lowercase reason strings given here. Do not mutate inputs.

</details>

## 35–45 min · Tests

Keep both starter tests. Add at least four focused tests including a boundary and a failure. Assert exact outputs and model calls. Use ReplayClient or a fake. A passing starter suite alone is insufficient.

<details>
<summary>45–55 min · Change request (required for full credit)</summary>

Also cap expected principal loss at 3000 cents per offer, inclusive. Apply before selection. If the best offer fails, consider all other sizes.

</details>

## 55–60 min · Debrief

How could you evaluate performance for applicants who received no offer? Include a short answer in NOTES.md or provide it verbally to the reviewer.

## Independent grader · 100 points

Review only this folder. Read both disclosures. Run the tests here, then check the following independently with fresh fixtures. Do not edit the submission. Each numbered criterion is worth 15 points. Award 5 per correct example or behavior separated by a vertical bar. Apply the change request unless evaluating an explicitly marked baseline. For a baseline, omit criterion 5 and report out of 85. Do not assume undocumented production requirements.

1. Reject over-request | allow exact request | no candidates gives none.
2. 100000 at .04 profitable | .0401 excluded | 10000 at 0 unprofitable.
3. 50000 at .01 beats 100000 at .04 | smaller size wins profit tie | input order irrelevant.
4. Invalid PD skipped individually | timeout gives offline | one call for all sizes.
5. 250000 at .02 allowed | 250001 at .02 excluded | smaller eligible alternative still considered.

6. Candidate tests (15) · 5 for boundary coverage, 5 for failure handling, 5 for call assertions on new cases.
7. Debrief (10) · 5 for a concrete risk and 5 for a measurable check or mitigation. Mark unavailable discussion as unassessed and report the assessed denominator.

Report the score by criterion, smallest reproducible failing inputs, expected versus actual results and one prioritized improvement. Separate observed failures from untested concerns. Do not supply a full solution unless requested.
