"""Offline model contract. Supply a mapping keyed by immutable request objects."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


class ModelUnavailable(Exception):
    pass


@dataclass(frozen=True)
class Offer:
    limit_cents: int
    pd: float


@dataclass(frozen=True)
class Application:
    id: str
    requested: int


@dataclass(frozen=True)
class Decision:
    limit_cents: int
    reason: str


class ModelClient(Protocol):
    def predict(self, item: Application) -> tuple[Offer, ...]:
        """May raise TimeoutError or ModelUnavailable."""
        ...


class ReplayClient:
    def __init__(self, records: dict[Application, tuple[Offer, ...] | Exception]):
        self.records = records
        self.calls: list[Application] = []

    def predict(self, item: Application) -> tuple[Offer, ...]:
        self.calls.append(item)
        value = self.records[item]
        if isinstance(value, Exception):
            raise value
        return value
