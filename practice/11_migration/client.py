from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class LegacyScore:
    fraud_bps: int


@dataclass(frozen=True)
class ClassScores:
    labels: tuple[str, ...]
    probabilities: tuple[str, ...]


class ModelClient:
    def __init__(self, records: dict[str, LegacyScore | ClassScores | TimeoutError]):
        self.records = records
        self.calls: list[str] = []

    def predict(self, payment_id: str) -> LegacyScore | ClassScores:
        self.calls.append(payment_id)
        response = self.records[payment_id]
        if isinstance(response, TimeoutError):
            raise response
        return response
