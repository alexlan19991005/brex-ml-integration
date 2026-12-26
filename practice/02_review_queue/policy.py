import math

from client import Transfer, ModelClient, ModelUnavailable


def decide(items: list[Transfer], k: int, client: ModelClient) -> tuple[str, ...]:
    """Implement the contract in README.md."""
    if k == 0:
        return ()

    fraud_prevention_rate = 0.8
    manual_review_cost_cents = 200
    large_failure_threshold_cents = 50000

    failures = []
    candidates = []

    for item in items:
        if item.recovered:
            continue
        try:
            p_fraud = client.predict(item)
        except (TimeoutError, ModelUnavailable):
            failures.append(item)
            continue
        if not math.isfinite(p_fraud) or p_fraud > 1 or p_fraud < 0:
            failures.append(item)
            continue

        net_savings_cents = (
            fraud_prevention_rate * p_fraud * item.cents - manual_review_cost_cents
        )
        if net_savings_cents > 0:
            candidates.append((item.id, net_savings_cents))

    candidates.sort(key=lambda candidate: (-candidate[1], candidate[0]))

    large_failures = [
        item for item in failures if item.cents >= large_failure_threshold_cents
    ]
    large_failures.sort(key=lambda item: (-item.cents, item.id))

    selected_ids = [item.id for item in large_failures[:1]]
    remaining_slots = k - len(selected_ids)
    selected_ids.extend(
        candidate_id for candidate_id, _ in candidates[:remaining_slots]
    )

    return tuple(selected_ids)
