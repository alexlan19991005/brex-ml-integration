# Brex ML Integration Practice

Eight independent Python exercises for the Brex ML Integration interview. Each gives you an existing model client and a business problem. The clients use fictional data and run offline with Python 3.10 or later. You only need the standard library.

**If you have finished 01–04, start with [05 · Expense categories](practice/05_autofill/README.md).** Each of the next four exercises gives you a different kind of model output. Allow about an hour per exercise.

| Exercise | What you'll work on |
|---|---|
| [01 · Card authorization](practice/01_card_risk/README.md) | Approve a purchase, ask for verification or decline it. |
| [02 · Fraud review queue](practice/02_review_queue/README.md) | Choose which transfers investigators should check first when time is limited. |
| [03 · Credit offers](practice/03_limit_offer/README.md) | Compare the profit of several credit limits under the lender's risk rules. |
| [04 · Credit renewal](practice/04_renewal/README.md) | Use consecutive risk estimates to update a company's credit limit. |
| [05 · Expense categories](practice/05_autofill/README.md) | Combine category probabilities to decide whether to fill in an expense or ask the employee. |
| [06 · Cash reserves](practice/06_cash_flow/README.md) | Use a range of forecasts to recommend how much cash a company should transfer today. |
| [07 · Unusual transfers](practice/07_aml/README.md) | Compare a transfer with its peers and tell an analyst when the evidence is too thin. |
| [08 · Fraud thresholds](practice/08_threshold/README.md) | Choose a cutoff that limits mistaken declines, then check it on a later month. |

## Run an exercise

Each folder has its own model client and tests. To try exercise 05, run these commands from the repository root.

```sh
cd practice/05_autofill
python3 -m unittest -v
```

Exercises 01–04 already contain implementations. In 05–08 the tests raise `NotImplementedError` until you implement the functions in that folder. Each README links to the files you need.

## Practice under interview conditions

Read the prompt and ask what you need to know before opening the interviewer's answers. Walk through one example, then implement and test the first version. Around minute 45, open the change request. Save the final five minutes for the discussion question.

<details>
<summary>Request an independent review</summary>

Give the reviewer the exercise directory and commit. State whether you completed the change request.

```text
Review only this exercise. Read its README and score my work against its rubric.
Run the tests from the exercise directory and try fresh inputs. If you cannot
run code, say so. Report points earned and the maximum assessed score.
For each failure, give the smallest example, expected result and actual result.
Separate confirmed issues from untested concerns. Recommend one fix.
Do not edit my submission or provide a replacement solution.
```

</details>
