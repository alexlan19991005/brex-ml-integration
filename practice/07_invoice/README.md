# 07 · Duplicate invoices

Check a shortlist of previous payments before paying an invoice.

**60 minutes · Python 3.10+ · standard library only.** Work inside this folder. Read client.py, implement policy.py and add cases in test_policy.py. Run `python3 -m unittest -v`. The two starter tests intentionally fail until you implement decide. No training, network access or real customer data.

## 0–8 min · Clarify

Before opening the contract, explain what information you would ask the interviewer for. Identify the decision unit, the meaning of the model output and the cost of a bad decision.

<details>
<summary>8–35 min · Interviewer answers and exact contract</summary>

`decide(item: Invoice, client: ModelClient) -> Decision`

Positive amount. Ignore self matches and repeated IDs, keeping first occurrence. No candidates means Decision("pay", None, "clear"). For each remaining ID predict duplicate probability for Pair(item.id, old_id). Use the maximum probability, never the sum. Break ties by lexicographically smaller old ID. Manual review costs 300 cents and prevents all duplicate loss. Paying loses the invoice amount if duplicate. Minimize expected cost, reviewing ties. Return "review" with winning ID and "risk" or "pay" with None and "clear". If any call fails or is invalid, stop immediately and return "review" with None and "offline" or "invalid" respectively.

Use the supplied frozen data classes. Inputs satisfy the stated domain unless a rule explicitly says otherwise. All scores represent probabilities and must be finite and in [0, 1]. Score types follow the client annotations. Use decimal arithmetic from string representations when comparing fractional amounts or probabilities. Dollar examples use USD. Integer money fields are cents unless explicitly labeled otherwise.

Only call predict on eligible items, once each in input order, with no retries. Catch TimeoutError and ModelUnavailable only. Unexpected exceptions must propagate. ReplayClient records calls and raises KeyError for missing fixtures, so an empty mapping can verify a bypass. Use exact lowercase reason strings given here. Do not mutate inputs.

</details>

## 35–45 min · Tests

Keep both starter tests. Add at least four focused tests including a boundary and a failure. Assert exact outputs and model calls. Use ReplayClient or a fake. A passing starter suite alone is insufficient.

<details>
<summary>45–55 min · Change request (required for full credit)</summary>

On an exact 1.0 stop immediately, even below review cost. Return "block" with that first exact match and "exact". A failure already encountered still stops processing.

</details>

## 55–60 min · Debrief

How would you measure missed duplicates when retrieval omits the right pair? Include a short answer in NOTES.md or provide it verbally to the reviewer.

## Independent grader · 100 points

Review only this folder. Read both disclosures. Run the tests here, then check the following independently with fresh fixtures. Do not edit the submission. Each numbered criterion is worth 15 points. Award 5 per correct example or behavior separated by a vertical bar. Apply the change request unless evaluating an explicitly marked baseline. For a baseline, omit criterion 5 and report out of 85. Do not assume undocumented production requirements.

1. Self ignored | repeated ID scored once | empty pays.
2. 10000 at .03 reviews | .029 pays | two .02 scores still pay.
3. Higher score wins | smaller ID wins ordinary tie | call order follows first appearance.
4. Invalid stops | timeout stops | unavailable does not expose partial winner.
5. Exact blocks small amounts | no call after exact | earlier failure dominates later exact.

6. Candidate tests (15) · 5 for boundary coverage, 5 for failure handling, 5 for call assertions on new cases.
7. Debrief (10) · 5 for a concrete risk and 5 for a measurable check or mitigation. Mark unavailable discussion as unassessed and report the assessed denominator.

Report the score by criterion, smallest reproducible failing inputs, expected versus actual results and one prioritized improvement. Separate observed failures from untested concerns. Do not supply a full solution unless requested.
