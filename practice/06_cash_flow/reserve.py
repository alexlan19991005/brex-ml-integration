from __future__ import annotations

from dataclasses import dataclass

from client import CashFlowClient


@dataclass(frozen=True)
class Advice:
    status: str
    reserve_cents: int | None = None
    transfer_cents: int | None = None


def advise(
    account_id: str,
    balance_cents: int,
    max_shortfall_pct: int,
    client: CashFlowClient,
    *,
    daily_floor_cents: int | None = None,
) -> Advice:
    """Recommend how much to hold and how much to transfer today."""
    raise NotImplementedError
