# 08 · Expense audit sampling

Sample low-risk expenses for audit while routing high-risk items for mandatory review.

**60 minutes · Python 3.10+ · standard library only.** Work inside this folder. Read client.py, implement policy.py and add cases in test_policy.py. Run `python3 -m unittest -v`. The two starter tests intentionally fail until you implement decide. No training, network access or real customer data.

## 0–8 min · Clarify

Before opening the contract, explain what information you would ask the interviewer for. Identify the decision unit, the meaning of the model output and the cost of a bad decision.

<details>
<summary>8–35 min · Interviewer answers and exact contract</summary>

`decide(items: list[Claim], audit_bps: int, client: ModelClient) -> list[Decision]`

Initially IDs are unique nonempty strings. audit_bps is an integer in [0, 10000]. Return one Decision per claim in original order. Exempt claims bypass prediction and sampling with "approve", "exempt". For others predict violation probability. Service failures or invalid scores yield "review" with "offline" or "invalid" and processing continues. Probability >= .05 yields "review", "risk". For remaining claims compute a stable bucket using the first eight hexadecimal digits of the SHA-256 digest of the exact UTF-8 ID as a base-16 integer modulo 10000. A bucket strictly below audit_bps yields "review", "audit". Otherwise return "approve", "low".

Use the supplied frozen data classes. Inputs satisfy the stated domain unless a rule explicitly says otherwise. All scores represent probabilities and must be finite and in [0, 1]. Score types follow the client annotations. Use decimal arithmetic from string representations when comparing fractional amounts or probabilities. Dollar examples use USD. Integer money fields are cents unless explicitly labeled otherwise.

Only call predict on eligible items, once each in input order, with no retries. Catch TimeoutError and ModelUnavailable only. Unexpected exceptions must propagate. ReplayClient records calls and raises KeyError for missing fixtures, so an empty mapping can verify a bypass. Use exact lowercase reason strings given here. Do not mutate inputs.

</details>

## 35–45 min · Tests

Keep both starter tests. Add at least four focused tests including a boundary and a failure. Assert exact outputs and model calls. Use ReplayClient or a fake. A passing starter suite alone is insufficient.

<details>
<summary>45–55 min · Change request (required for full credit)</summary>

For identical claims reuse the first decision and preserve output multiplicity. If any ID appears with conflicting exempt flags, raise ValueError before any model call. Reject rates outside [0, 10000] with ValueError before scoring.

</details>

## 55–60 min · Debrief

How would you estimate low-risk violation rates at different sampling rates? Include a short answer in NOTES.md or provide it verbally to the reviewer.

## Independent grader · 100 points

Review only this folder. Read both disclosures. Run the tests here, then check the following independently with fresh fixtures. Do not edit the submission. Each numbered criterion is worth 15 points. Award 5 per correct example or behavior separated by a vertical bar. Apply the change request unless evaluating an explicitly marked baseline. For a baseline, omit criterion 5 and report out of 85. Do not assume undocumented production requirements.

1. Exempt bypass | .05 risk before audit | .049 low at zero rate.
2. Rate 10000 samples all eligible | bucket equality excluded | bucket plus one includes.
3. Stable across reordered batches | UTF-8 IDs unchanged | preserve output order.
4. Timeout continues | negative score invalid | NaN invalid even at full sampling.
5. Identical duplicates reuse even after timeout | conflicts rejected before prediction | invalid rate rejected before prediction.

6. Candidate tests (15) · 5 for boundary coverage, 5 for failure handling, 5 for call assertions on new cases.
7. Debrief (10) · 5 for a concrete risk and 5 for a measurable check or mitigation. Mark unavailable discussion as unassessed and report the assessed denominator.

Report the score by criterion, smallest reproducible failing inputs, expected versus actual results and one prioritized improvement. Separate observed failures from untested concerns. Do not supply a full solution unless requested.
