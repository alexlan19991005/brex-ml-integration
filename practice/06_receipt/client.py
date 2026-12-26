from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Cell:
    text: str
    revision: int


@dataclass(frozen=True)
class Reading:
    field: str
    text: str
    confidence: float


class ReceiptClient:
    def __init__(self, readings: tuple[Reading, ...]):
        self.readings = readings
        self.calls: list[str] = []

    def predict(self, image_id: str) -> tuple[Reading, ...]:
        self.calls.append(image_id)
        return self.readings
