from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Attempt:
    card_id: str
    minute: int
    cents: int


@dataclass(frozen=True)
class Features:
    previous_count: int
    previous_cents: int


class VelocityClient:
    def __init__(self, alerts: dict[Features, bool]):
        self.alerts = alerts
        self.calls: list[Features] = []

    def predict(self, features: Features) -> bool:
        self.calls.append(features)
        return self.alerts.get(features, False)
