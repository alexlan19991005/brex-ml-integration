import math
from decimal import Decimal

from client import Transfer, ModelClient, ModelUnavailable


def decide(items: list[Transfer], k: int, client: ModelClient) -> tuple[str, ...]:
    if k == 0:
        return ()

    scored = []
    failed = []
    for item in items:
        if item.recovered:
            continue
        try:
            p = client.predict(item)
        except (TimeoutError, ModelUnavailable):
            failed.append(item)
            continue
        if not isinstance(p, (int, float)) or isinstance(p, bool):
            failed.append(item)
            continue
        if not math.isfinite(p) or p < 0 or p > 1:
            failed.append(item)
            continue
        savings = Decimal("0.8") * Decimal(str(p)) * item.cents - 200
        if savings > 0:
            scored.append((savings, item.id))

    scored.sort(key=lambda x: (-x[0], x[1]))

    result = []
    big = [f for f in failed if f.cents >= 50000]
    if big:
        big.sort(key=lambda f: (-f.cents, f.id))
        result.append(big[0].id)

    for _, tid in scored:
        if len(result) >= k:
            break
        result.append(tid)
    return tuple(result)
