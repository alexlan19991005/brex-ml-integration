from dataclasses import dataclass
from enum import Enum
from typing import Protocol


@dataclass(frozen=True)
class Expense:
    expense_id: str
    amount_cents: int


class Action(str, Enum):
    APPROVE = "approve"
    REVIEW = "review"


@dataclass(frozen=True)
class Decision:
    action: Action
    reason: str


class ModelUnavailable(Exception):
    pass


class ModelClient(Protocol):
    def predict(self, expense: Expense) -> float:
        """May raise TimeoutError or ModelUnavailable."""
        ...


class ReplayClient:
    """Offline recordings for the demo. Unknown IDs simulate an outage."""

    def predict(self, expense: Expense) -> float:
        if expense.expense_id == "slow":
            raise TimeoutError("prediction deadline exceeded")
        scores = {
            "lunch": 0.03,
            "hotel": 0.03,
            "cost_tie": 0.035,
            "invalid_score": float("nan"),
            # Keep earlier demo IDs working for existing callers.
            "a": 0.03,
            "b": 0.03,
            "c": 0.035,
            "bad": float("nan"),
        }
        if expense.expense_id not in scores:
            raise ModelUnavailable("no recording")
        return scores[expense.expense_id]
