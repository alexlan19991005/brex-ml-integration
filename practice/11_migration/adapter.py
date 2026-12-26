from __future__ import annotations

from dataclasses import dataclass

from client import ModelClient


@dataclass(frozen=True)
class Comparison:
    live_bps: int
    shadow_bps: int | None
    status: str


def compare(
    payment_id: str, live: ModelClient, shadow: ModelClient
) -> Comparison:
    raise NotImplementedError
