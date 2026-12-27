from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Prediction:
    label: str
    probability_bps: int


class CategoryClient:
    def __init__(self, replies: dict[str, tuple[Prediction, ...] | TimeoutError]):
        self.replies = replies
        self.calls: list[str] = []

    def predict(self, expense_id: str) -> tuple[Prediction, ...]:
        self.calls.append(expense_id)
        reply = self.replies[expense_id]
        if isinstance(reply, TimeoutError):
            raise reply
        return reply
