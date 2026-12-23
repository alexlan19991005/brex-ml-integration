import math
from decimal import Decimal

from client import Purchase, Decision, ModelClient, ModelUnavailable


def decide(item: Purchase, client: ModelClient) -> Decision:
    if item.frozen:
        return Decision("decline", "frozen")

    try:
        p = client.predict(item)
    except (TimeoutError, ModelUnavailable):
        return Decision("challenge", "offline")

    if not isinstance(p, (int, float)) or isinstance(p, bool):
        return Decision("challenge", "invalid")
    if not math.isfinite(p) or p < 0 or p > 1:
        return Decision("challenge", "invalid")

    p = Decimal(str(p))
    amount = Decimal(item.cents)
    costs = [
        ("decline", Decimal(800) * (1 - p)),
        ("challenge", Decimal(100) + Decimal("0.2") * p * amount),
        ("approve", p * amount),
    ]
    if item.cents >= 100000:
        costs = [c for c in costs if c[0] != "approve"]
        reason = "restricted"
    else:
        reason = "cost"

    action = min(costs, key=lambda c: c[1])[0]
    return Decision(action, reason)
