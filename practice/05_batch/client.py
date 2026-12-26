from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Prediction:
    vendor_id: str
    category: str


class BatchClient:
    def __init__(self, replies: list[tuple[Prediction, ...] | TimeoutError]):
        self.replies = replies
        self.calls: list[tuple[str, ...]] = []

    def predict_many(self, vendor_ids: tuple[str, ...]) -> tuple[Prediction, ...]:
        self.calls.append(vendor_ids)
        if not 1 <= len(vendor_ids) <= 3:
            raise ValueError("each request needs one to three IDs")
        response = self.replies[len(self.calls) - 1]
        if isinstance(response, TimeoutError):
            raise response
        return response
