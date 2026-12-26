from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Prediction:
    label: str
    basis_points: int


@dataclass(frozen=True)
class Suggestion:
    account: str
    basis_points: int


class CategoryClient:
    def __init__(self, scores: dict[str, tuple[Prediction, ...]]):
        self.scores = scores
        self.calls: list[str] = []

    def predict(self, expense_id: str) -> tuple[Prediction, ...]:
        self.calls.append(expense_id)
        return self.scores[expense_id]
