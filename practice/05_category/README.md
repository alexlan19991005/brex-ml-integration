# 05 · Category autofill

Suggest an accounting category from a noisy candidate list.

**60 minutes · Python 3.10+ · standard library only.** Work inside this folder. Read client.py, implement policy.py and add cases in test_policy.py. Run `python3 -m unittest -v`. The two starter tests intentionally fail until you implement decide. No training, network access or real customer data.

## 0–8 min · Clarify

Before opening the contract, explain what information you would ask the interviewer for. Identify the decision unit, the meaning of the model output and the cost of a bad decision.

<details>
<summary>8–35 min · Interviewer answers and exact contract</summary>

`decide(item: Expense, client: ModelClient) -> Decision`

Preserve non-None existing with "existing" without scoring, even outside allowed. Empty allowed returns None with "empty" without scoring. Otherwise predict independent confidence scores. Keep allowed labels by exact match and valid scores only. Merge duplicate labels by maximum. If none survive return None with "empty". Suggest the top label with "suggest" only when its score is >= .80 and exceeds the second label by at least .10 (use zero when absent). Otherwise return None with "uncertain". Service failure returns None with "offline".

Use the supplied frozen data classes. Inputs satisfy the stated domain unless a rule explicitly says otherwise. All scores represent probabilities and must be finite and in [0, 1]. Score types follow the client annotations. Use decimal arithmetic from string representations when comparing fractional amounts or probabilities. Dollar examples use USD. Integer money fields are cents unless explicitly labeled otherwise.

Only call predict on eligible items, once each in input order, with no retries. Catch TimeoutError and ModelUnavailable only. Unexpected exceptions must propagate. ReplayClient records calls and raises KeyError for missing fixtures, so an empty mapping can verify a bypass. Use exact lowercase reason strings given here. Do not mutate inputs.

</details>

## 35–45 min · Tests

Keep both starter tests. Add at least four focused tests including a boundary and a failure. Assert exact outputs and model calls. Use ReplayClient or a fake. A passing starter suite alone is insufficient.

<details>
<summary>45–55 min · Change request (required for full credit)</summary>

Exclude "Other" before eligibility and ranking. If it is the only allowed label bypass prediction. Preserve existing values.

</details>

## 55–60 min · Debrief

How would you distinguish useful suggestions from user inertia? Include a short answer in NOTES.md or provide it verbally to the reviewer.

## Independent grader · 100 points

Review only this folder. Read both disclosures. Run the tests here, then check the following independently with fresh fixtures. Do not edit the submission. Each numbered criterion is worth 15 points. Award 5 per correct example or behavior separated by a vertical bar. Apply the change request unless evaluating an explicitly marked baseline. For a baseline, omit criterion 5 and report out of 85. Do not assume undocumented production requirements.

1. Preserve existing | empty allowed bypasses | disallowed top label ignored.
2. Maximum per duplicate | unsorted candidates ranked | tied leaders abstain.
3. Single .80 suggests | .80 vs .70 suggests | .85 vs .76 abstains.
4. NaN ignored | all invalid gives empty | timeout gives offline.
5. Other alone bypasses | Other cannot suppress a valid runner-up | existing Other survives.

6. Candidate tests (15) · 5 for boundary coverage, 5 for failure handling, 5 for call assertions on new cases.
7. Debrief (10) · 5 for a concrete risk and 5 for a measurable check or mitigation. Mark unavailable discussion as unassessed and report the assessed denominator.

Report the score by criterion, smallest reproducible failing inputs, expected versus actual results and one prioritized improvement. Separate observed failures from untested concerns. Do not supply a full solution unless requested.
