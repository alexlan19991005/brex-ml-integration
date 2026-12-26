from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Outcome:
    transfer_id: str
    day: int
    cents: int
    fraud: bool | None


class SnapshotClient:
    def __init__(self, scores: dict[str, int | TimeoutError]):
        self.scores = scores
        self.calls: list[str] = []

    def predict(self, transfer_id: str) -> int:
        self.calls.append(transfer_id)
        score = self.scores[transfer_id]
        if isinstance(score, TimeoutError):
            raise score
        return score
