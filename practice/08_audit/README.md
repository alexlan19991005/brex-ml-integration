# 08 · Investigate three audit complaints

Two companies both submitted claim 42. One company's risk review appeared on the other company's report. A second report lost rows during a service outage. A third included an expense just outside the sampling range.

You inherit a running implementation. Reproduce each complaint, explain why it happens and repair `audit_claims`. Some tests already fail. Add a regression test for the incident the tests miss before changing the code.

Open [client.py](client.py) for the supplied types and model behavior. Work in [policy.py](policy.py) and [test_policy.py](test_policy.py). Run `python3 -m unittest -v` from this directory.

<details>
<summary>Interviewer answers · open after asking your questions</summary>

The report must contain one `Result` for every input position, in the same order. A claim belongs to a company. Only the combination of company and claim ID identifies it. Neither string contains a slash.

- Reject an integer sampling rate outside 0 through 10,000 with `ValueError` before scoring.
- An exempt claim gets `"exempt"` without a call. For other claims the client returns a valid probability or raises `TimeoutError`. A timeout requires manual review with reason `"offline"`. Continue the report.
- Scores of at least 5% need review with reason `"risk"`. For lower scores, use the supplied `audit_bucket`. At a rate of 250 basis points, buckets 0 through 249 get `"audit"`. Everyone else gets `"approve"`.
- Score each distinct nonexempt claim once in order of first appearance. Reuse the result for repeats within this report, even after a timeout. Start fresh for each report.

For example, North's claim 42 scores 20% and South's scores 1%. With sampling off, the reasons should be `["risk", "approve"]`. Reversing the input should reverse those reasons. Keep the supplied bucket function unchanged.

</details>

<details>
<summary>Change request · open after the first version works</summary>

Upstream now sometimes sends two copies of the same company's claim with different exemption flags. Reject the entire report with `ValueError` before making **any** model calls. Write a test where the conflict occurs at the end of a batch that begins with a valid, nonexempt claim.

</details>

### Discuss

How would you tell which companies received a wrong report and which received an incomplete one?

<details>
<summary>Reviewer guide · open after the exercise</summary>

Run the tests and try new inputs. Award each row only when all its checks pass. For a baseline review, omit the fifth row (85 possible points). If the discussion is unavailable, subtract 10 more from the maximum.

| Points | What to check |
|---:|---|
| 25 | Same ID in different companies produces independent results in either order. |
| 20 | A timeout keeps its row. Identical repeats reuse that outcome and subsequent claims still run. |
| 15 | Both ends of the sampling range and the exact bucket boundary work. High risk takes precedence. |
| 15 | Tests reproduce the missing-row incident and check call order and the length of the report. |
| 15 | Conflicting flags reject the batch before scoring. Different companies may disagree. |
| 10 | The answer to the discussion question uses a concrete example and explains its impact. |

</details>
