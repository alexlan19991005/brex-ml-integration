from client import Offer, Application, Decision, ModelClient, ModelUnavailable
import math
from decimal import Decimal


def decide(item: Application, client: ModelClient) -> Decision:
    """Implement the contract in README.md."""
    pd_thresh = 0.04
    exp_interchange = Decimal("0.03")
    exp_default_loss_rate = Decimal("0.60")
    max_principal_loss = 3000

    try:
        offers = client.predict(item)
    except (TimeoutError, ModelUnavailable):
        return Decision(0, "offline")

    legit_offers = [
        i for i in offers if math.isfinite(i.pd) and i.pd <= pd_thresh and i.pd >= 0
    ]
    if len(legit_offers) == 0:
        return Decision(0, "none")

    legit_offers_w_utility = [
        {
            "exp_utility": i.limit_cents * (1 - i.pd) * exp_interchange
            - i.limit_cents * i.pd * exp_default_loss_rate
            - 500,
            "limit_cents": i.limit_cents,
        }
        for i in legit_offers
        if (i.limit_cents * i.pd * exp_default_loss_rate) <= max_principal_loss
        and i.limit_cents <= item.requested
    ]
    if len(legit_offers_w_utility) > 0:
        best_offer = sorted(
            legit_offers_w_utility,
            key=lambda offer: (-offer["exp_utility"], offer["limit_cents"]),
        )[0]

        if best_offer["exp_utility"] > 0:
            return Decision(best_offer["limit_cents"], "offer")

    return Decision(0, "none")
