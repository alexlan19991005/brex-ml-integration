import math
from decimal import Decimal

from client import Purchase, Decision, ModelClient, ModelUnavailable


def decide(item: Purchase, client: ModelClient) -> Decision:
    if item.frozen:
        return Decision("decline", "frozen")

    try:
        probability = client.predict(item)
    except (TimeoutError, ModelUnavailable):
        return Decision("challenge", "offline")

    if not isinstance(probability, (int, float)) or isinstance(probability, bool):
        return Decision("challenge", "invalid")
    if not math.isfinite(probability) or probability < 0 or probability > 1:
        return Decision("challenge", "invalid")

    probability = Decimal(str(probability))
    amount = Decimal(item.cents)
    options = [
        ("decline", Decimal(800) * (1 - probability)),
        ("challenge", Decimal(100) + Decimal("0.2") * probability * amount),
        ("approve", probability * amount),
    ]
    if item.cents >= 100000:
        options = [option for option in options if option[0] != "approve"]
        reason = "restricted"
    else:
        reason = "cost"

    action = min(options, key=lambda option: option[1])[0]
    return Decision(action, reason)
