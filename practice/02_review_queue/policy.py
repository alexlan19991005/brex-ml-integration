import math
from decimal import Decimal

from client import Transfer, ModelClient, ModelUnavailable


def decide(items: list[Transfer], k: int, client: ModelClient) -> tuple[str, ...]:
    if k == 0:
        return ()

    candidates = []
    failures = []
    for item in items:
        if item.recovered:
            continue
        try:
            probability = client.predict(item)
        except (TimeoutError, ModelUnavailable):
            failures.append(item)
            continue
        if not isinstance(probability, (int, float)) or isinstance(probability, bool):
            failures.append(item)
            continue
        if not math.isfinite(probability) or probability < 0 or probability > 1:
            failures.append(item)
            continue
        savings = Decimal("0.8") * Decimal(str(probability)) * item.cents - 200
        if savings > 0:
            candidates.append((savings, item.id))

    candidates.sort(key=lambda candidate: (-candidate[0], candidate[1]))

    selected_ids = []
    large_failures = [item for item in failures if item.cents >= 50000]
    if large_failures:
        large_failures.sort(key=lambda item: (-item.cents, item.id))
        selected_ids.append(large_failures[0].id)

    for savings, transfer_id in candidates:
        if len(selected_ids) >= k:
            break
        selected_ids.append(transfer_id)
    return tuple(selected_ids)
