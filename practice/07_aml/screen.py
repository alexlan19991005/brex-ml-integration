from __future__ import annotations

from dataclasses import dataclass

from client import AnomalyClient


@dataclass(frozen=True)
class Screening:
    action: str
    lower_count: int | None
    sample_size: int


def screen(
    transfer_id: str,
    segment: str,
    history: dict[str, list[float]],
    client: AnomalyClient,
    *,
    recent: dict[str, list[float]] | None = None,
) -> Screening:
    """Compare one transfer with earlier transfers from the same customer group."""
    raise NotImplementedError
