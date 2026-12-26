from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Invoice:
    invoice_id: str
    payment_ids: tuple[str, ...]


class MatchClient:
    def __init__(self, scores: dict[tuple[str, str], int]):
        self.scores = scores
        self.calls: list[tuple[str, str]] = []

    def predict(self, invoice_id: str, payment_id: str) -> int:
        pair = (invoice_id, payment_id)
        self.calls.append(pair)
        return self.scores[pair]
