"""Offline model contract. Supply a mapping keyed by immutable request objects."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


class ModelUnavailable(Exception):
    pass


@dataclass(frozen=True)
class Account:
    id: str
    limit: int
    balance: int
    prior: float | None
    age_days: int


@dataclass(frozen=True)
class Decision:
    limit: int
    reason: str


class ModelClient(Protocol):
    def predict(self, item: Account) -> float:
        """May raise TimeoutError or ModelUnavailable."""
        ...


class ReplayClient:
    def __init__(self, records: dict[Account, float | Exception]):
        self.records = records
        self.calls: list[Account] = []

    def predict(self, item: Account) -> float:
        self.calls.append(item)
        value = self.records[item]
        if isinstance(value, Exception):
            raise value
        return value
