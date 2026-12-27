from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Forecast:
    p10_cents: int
    p50_cents: int
    p90_cents: int
    p95_cents: int


class CashFlowClient:
    def __init__(self, replies: dict[str, Forecast | TimeoutError]):
        self.replies = replies
        self.calls: list[str] = []

    def predict(self, account_id: str) -> Forecast:
        self.calls.append(account_id)
        reply = self.replies[account_id]
        if isinstance(reply, TimeoutError):
            raise reply
        return reply
