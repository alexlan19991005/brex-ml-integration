"""Offline model contract. Supply a mapping keyed by immutable request objects."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


class ModelUnavailable(Exception):
    pass


@dataclass(frozen=True)
class Purchase:
    id: str
    cents: int
    frozen: bool


@dataclass(frozen=True)
class Decision:
    action: str
    reason: str


class ModelClient(Protocol):
    def predict(self, item: Purchase) -> float:
        """May raise TimeoutError or ModelUnavailable."""
        ...


class ReplayClient:
    def __init__(self, records: dict[Purchase, float | Exception]):
        self.records = records
        self.calls: list[Purchase] = []

    def predict(self, item: Purchase) -> float:
        self.calls.append(item)
        value = self.records[item]
        if isinstance(value, Exception):
            raise value
        return value
