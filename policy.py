from client import Action, Decision, Expense, ModelClient, ModelUnavailable


def decide(expense: Expense, client: ModelClient) -> Decision:
    """Return a routing action and a stable, nonempty reason code."""
    raise NotImplementedError("Implement the routing policy")
