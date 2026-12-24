from client import Purchase, Decision, ModelClient, ModelUnavailable
import math


def _calculate_scenario_grid(p_fraud, item):
    false_decline_cost_cents = 800
    manual_review_cost_cents = 100
    manual_review_false_negative_rate = 0.2

    return {
        "decline": (false_decline_cost_cents * (1 - p_fraud), 0),
        "challenge": (
            manual_review_cost_cents
            + manual_review_false_negative_rate * item.cents * p_fraud,
            1,
        ),
        "approve": (item.cents * p_fraud, 2),
    }


def decide(item: Purchase, client: ModelClient) -> Decision:
    """Implement the contract in README.md."""
    restricted_amount_cents = 100000

    if item.frozen:
        return Decision("decline", "frozen")

    try:
        p_fraud = client.predict(item)
    except (TimeoutError, ModelUnavailable):
        return Decision("challenge", "offline")

    if not math.isfinite(p_fraud) or p_fraud > 1 or p_fraud < 0:
        return Decision("challenge", "invalid")

    # return a dict of action: expected utility
    scenario_grid = _calculate_scenario_grid(p_fraud, item)

    if item.cents >= restricted_amount_cents:
        del scenario_grid["approve"]
        reason = "restricted"
    else:
        reason = "cost"

    best_action = min(scenario_grid, key=scenario_grid.get)
    return Decision(best_action, reason)
