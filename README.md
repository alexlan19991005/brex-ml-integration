# Brex ML Integration Practice

Eight independent Python exercises for the Brex ML Integration interview. Each gives you an existing model client and a business problem. The clients use fictional data and run offline with Python 3.10 or later. You only need the standard library.

**Finished 01–04? Start with [05 · Batch predictions](practice/05_batch/README.md).** The remaining four exercises cover different parts of an ML application. Allow about an hour for each.

| Exercise | What you'll work on |
|---|---|
| [01 · Card authorization](practice/01_card_risk/README.md) | Approve a purchase, ask for verification or decline it. |
| [02 · Fraud review queue](practice/02_review_queue/README.md) | Choose which transfers investigators should check first when time is limited. |
| [03 · Credit offers](practice/03_limit_offer/README.md) | Compare the profit of several credit limits under the lender's risk rules. |
| [04 · Credit renewal](practice/04_renewal/README.md) | Use consecutive risk estimates to update a company's credit limit. |
| [05 · Batch predictions](practice/05_batch/README.md) | Put category predictions back on the right expenses when replies arrive out of order or go missing. |
| [06 · Checkout history](practice/06_velocity/README.md) | Reconstruct what the fraud model knew in the ten minutes before each purchase. |
| [07 · Cash alerts](practice/07_alerts/README.md) | Send one warning per shortfall, even when forecast updates arrive twice or out of order. |
| [08 · Cache review](practice/08_cache/README.md) | Reproduce a model rollout bug that the existing test missed, then repair the cache. |

## Run an exercise

Open its README and run the tests inside that exercise's folder. Each folder has its own `client.py`. To start exercise 05 from the repository root, run

```sh
cd practice/05_batch
python3 -m unittest -v
```

Exercises 01–04 already contain implementations. In 05–07 the tests reach `NotImplementedError` until you write the missing code. In 08 the supplied test passes. Your first task is to write tests that expose the reported bugs.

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
