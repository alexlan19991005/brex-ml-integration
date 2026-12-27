from __future__ import annotations

from dataclasses import dataclass
from math import sqrt


@dataclass(frozen=True)
class Transaction:
    transaction_id: str
    amount_cents: int
    fraud: bool


class FraudClient:
    """Return the score that was available at payment time, in basis points."""

    def __init__(self, scores: dict[str, int | TimeoutError]):
        self.scores = scores
        self.calls: list[str] = []

    def predict(self, transaction_id: str) -> int:
        self.calls.append(transaction_id)
        score = self.scores[transaction_id]
        if isinstance(score, TimeoutError):
            raise score
        return score


def upper_false_decline_rate(false_declines: int, legitimate: int) -> float:
    """One-sided 95% Wilson upper bound as a fraction for independent payments."""
    if legitimate <= 0:
        raise ValueError("At least one legitimate payment is required.")
    z_score = 1.6448536269514722
    rate = false_declines / legitimate
    adjustment = z_score**2 / legitimate
    margin = z_score * sqrt((rate * (1 - rate) + adjustment / 4) / legitimate)
    return (rate + adjustment / 2 + margin) / (1 + adjustment)
