from client import Action, Decision, Expense, ModelClient, ModelUnavailable, Threshold


def decide(expense: Expense, client: ModelClient, Strategy = "conservative") -> Decision:
    """Return a routing action and a stable, nonempty reason code."""
    threshold = Threshold.CONSERVATIVE if Strategy == "conservative" else Threshold.AGGRESSIVE
    try:
        prediction = client.predict(expense)
        if prediction > threshold:
            return Decision(Action.REVIEW, "above threshold")
        return Decision(Action.APPROVE, "below threshold")
    except ModelUnavailable:
        return Decision(Action.REVIEW, "model unavailable")