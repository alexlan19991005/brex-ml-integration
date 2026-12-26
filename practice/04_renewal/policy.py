from __future__ import annotations

from client import Account, Decision, ModelClient, ModelUnavailable

import math
from decimal import Decimal

stale_age_days = 7
criteria = [
    {
        "threshold": Decimal("0.20"),
        "cut_rate": Decimal("0.5"),
        "reason": "urgent",
        "requires_prior": False,
    },
    {
        "threshold": Decimal("0.08"),
        "cut_rate": Decimal("0.2"),
        "reason": "cut",
        "requires_prior": True,
    },
]


def _is_valid_probability(value: float | None) -> bool:
    return value is not None and math.isfinite(value) and 0 <= value <= 1


def decide(item: Account, client: ModelClient) -> Decision:
    """Implement the contract in README.md."""
    if item.age_days > stale_age_days:
        return Decision(item.limit, "stale")

    try:
        pred = client.predict(item)
    except (TimeoutError, ModelUnavailable):
        return Decision(item.limit, "offline")

    if not _is_valid_probability(pred):
        return Decision(item.limit, "invalid")

    pred_decimal = Decimal(str(pred))

    for criterion in criteria:
        if pred_decimal < criterion["threshold"]:
            continue
        if criterion["requires_prior"] and not (
            _is_valid_probability(item.prior)
            and Decimal(str(item.prior)) >= criterion["threshold"]
        ):
            continue

        reduced_limit = int(Decimal(item.limit) * (1 - criterion["cut_rate"]))
        new_limit = max(item.balance, reduced_limit)

        if new_limit < item.limit:
            return Decision(new_limit, criterion["reason"])
        return Decision(item.limit, "hold")

    return Decision(item.limit, "hold")
