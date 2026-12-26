from __future__ import annotations

from dataclasses import dataclass

from client import Outcome, SnapshotClient


@dataclass(frozen=True)
class Report:
    threshold: int
    reviewed: int
    caught_cents: int
    missed_cents: int
    unscored: int


def replay(
    outcomes: list[Outcome],
    as_of_day: int,
    thresholds: list[int],
    client: SnapshotClient,
    *,
    daily_capacity: int | None = None,
) -> list[Report]:
    raise NotImplementedError
