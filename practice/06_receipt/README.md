# 06 · Receipt autofill

Use OCR predictions to fill missing receipt fields without overwriting edits.

**60 minutes · Python 3.10+ · standard library only.** Work inside this folder. Read client.py, implement policy.py and add cases in test_policy.py. Run `python3 -m unittest -v`. The two starter tests intentionally fail until you implement decide. No training, network access or real customer data.

## 0–8 min · Clarify

Before opening the contract, explain what information you would ask the interviewer for. Identify the decision unit, the meaning of the model output and the cost of a bad decision.

<details>
<summary>8–35 min · Interviewer answers and exact contract</summary>

`decide(item: Receipt, client: ModelClient) -> dict[str, str]`

Return only proposed changes. Recognized names are merchant, currency, total. Bypass prediction if all three are locked. Service failure returns {}. Ignore locked or unknown fields, invalid scores and invalid values. Strip surrounding whitespace. Merchant must be nonempty with confidence >= .80. Currency must be exactly USD or CAD with confidence >= .95. Total must be a positive ASCII decimal string with exactly two fractional digits, at least one integer digit, no sign or separators, confidence >= .98. Preserve stripped values. For each name choose the highest confidence valid candidate, first in input on ties.

Use the supplied frozen data classes. Inputs satisfy the stated domain unless a rule explicitly says otherwise. All scores represent probabilities and must be finite and in [0, 1]. Score types follow the client annotations. Use decimal arithmetic from string representations when comparing fractional amounts or probabilities. Dollar examples use USD. Integer money fields are cents unless explicitly labeled otherwise.

Only call predict on eligible items, once each in input order, with no retries. Catch TimeoutError and ModelUnavailable only. Unexpected exceptions must propagate. ReplayClient records calls and raises KeyError for missing fixtures, so an empty mapping can verify a bypass. Use exact lowercase reason strings given here. Do not mutate inputs.

</details>

## 35–45 min · Tests

Keep both starter tests. Add at least four focused tests including a boundary and a failure. Assert exact outputs and model calls. Use ReplayClient or a fake. A passing starter suite alone is insufficient.

<details>
<summary>45–55 min · Change request (required for full credit)</summary>

A proposed total requires a proposed currency in the same result or a locked currency (assumed valid). Keep unrelated suggestions.

</details>

## 55–60 min · Debrief

Which field errors would you prioritize and how would you measure corrections? Include a short answer in NOTES.md or provide it verbally to the reviewer.

## Independent grader · 100 points

Review only this folder. Read both disclosures. Run the tests here, then check the following independently with fresh fixtures. Do not edit the submission. Each numbered criterion is worth 15 points. Award 5 per correct example or behavior separated by a vertical bar. Apply the change request unless evaluating an explicitly marked baseline. For a baseline, omit criterion 5 and report out of 85. Do not assume undocumented production requirements.

1. All locked bypass | partial lock preserved | unknown field ignored.
2. Strip merchant | currency .949 omitted | total .98 passes with currency.
3. Reject 0.00 | reject 1e2 | reject 7.5.
4. First valid tie wins | invalid high score cannot hide valid lower value | timeout returns {}.
5. Unpaired total removed | locked currency permits total | proposed currency after total permits total.

6. Candidate tests (15) · 5 for boundary coverage, 5 for failure handling, 5 for call assertions on new cases.
7. Debrief (10) · 5 for a concrete risk and 5 for a measurable check or mitigation. Mark unavailable discussion as unassessed and report the assessed denominator.

Report the score by criterion, smallest reproducible failing inputs, expected versus actual results and one prioritized improvement. Separate observed failures from untested concerns. Do not supply a full solution unless requested.
