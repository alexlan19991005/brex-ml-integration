# 06 · How much cash should the company move today?

A company has USD 70,000 in its payroll account. The treasurer will accept at most a 10% chance of a negative balance at the end of the week. The model forecasts how much the company will pay out over the next seven days after accounting for deposits.

Write `advise` in [reserve.py](reserve.py). Tell the treasurer how much cash to hold today and how much extra cash to transfer into the account.

Read [client.py](client.py) and [test_reserve.py](test_reserve.py). Ask what each forecast measures and how to handle a risk target that falls between two estimates.

<details>
<summary>What the interviewer tells you</summary>

### What the forecast means

The model predicts **total payments minus total deposits over seven days**. A negative amount means deposits exceed payments. The forecast excludes any transfer that you recommend today.

| Forecast | Net outflow in USD | Model estimate |
|---|---:|---|
| P10 | 30,000 | Net outflow stays at or below this amount in 10% of comparable weeks. |
| P50 | 50,000 | This is the median. |
| P90 | 85,000 | Net outflow exceeds this amount in about 10% of comparable weeks. |
| P95 | 110,000 | Net outflow exceeds this amount in about 5% of comparable weeks. |

Use the model's estimates for this exercise. The company wants to hold as little cash as possible while meeting its target. A target of 10% calls for P90. With USD 70,000 already available, the company needs USD 15,000 more to reach USD 85,000.

The code represents money in integer **cents**. The target of 10% enters the function as `10`. This example returns `Advice("ready", 8_500_000, 1_500_000)`. The two amounts are the required reserve and the extra transfer, in that order.

### How much risk will the treasurer accept?

The caller supplies a nonnegative balance and a whole percentage from 0 to 50 in `max_shortfall_pct`. Choose the lowest available percentile that meets the target. If the treasurer accepts a 7% shortfall risk, the reserve must cover at least 93% of outcomes. The model skips from P90 to P95, so use P95. Do not interpolate.

The model cannot support a shortfall target below 5%. In that case, return `Advice("unsupported")` without a call.

### When to withhold advice

For a supported target, call `client.predict(account_id)` once. A timeout gives `Advice("offline")`. If any higher percentile predicts a smaller amount than a lower percentile, return `Advice("invalid")`. Equal amounts are fine.

If the chosen estimate is negative, the reserve is zero. If the balance covers the reserve, the extra transfer is zero. For any status other than `"ready"`, leave both amounts as `None` so the app cannot confuse missing advice with a zero transfer.

Run `python3 -m unittest -v` here. Add tests for an unsupported target, net inflows and a timeout. Check the number of model calls.

</details>

<details>
<summary>Change request · payroll leaves on Tuesday</summary>

The treasurer now needs a minimum balance every day. The company starts with USD 70,000 and pays USD 90,000 on Tuesday. It also receives USD 40,000. What happens if the deposit arrives on Monday? What if it arrives on Thursday? Both weeks have the same net outflow. Can the weekly forecast tell you whether the company missed payroll?

Explain your answer. When the caller sets `daily_floor_cents` to any nonnegative value, including zero, return `Advice("daily_forecast_needed")` without calling this model. This rule takes precedence over the risk target. Keep the weekly behavior when the argument is `None`.

</details>

### Discuss

What quantity would you forecast to cover the lowest balance during the week? How would you check whether the P90 advice met the promised coverage on past weeks?

<details>
<summary>Reviewer guide · 100 points</summary>

| Points | What to verify |
|---:|---|
| 25 | The function handles 50%, 10%, 7%, 5% and targets below 5% correctly. |
| 20 | Reserve and transfer differ when the account already has funds. Neither can be negative. |
| 15 | The function accepts equal forecasts and handles crossed estimates and timeouts. |
| 15 | New tests verify the amounts, missing advice and skipped calls. |
| 15 | A daily requirement takes priority. The candidate can explain why timing matters. |
| 10 | The candidate identifies a useful forecast and a way to check historical coverage. |

For a baseline review, omit the change request and score out of 85.

</details>
