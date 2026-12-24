"""Offline model contract. Supply a mapping keyed by immutable request objects."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


class ModelUnavailable(Exception):
    pass


@dataclass(frozen=True)
class Expense:
    id: str
    allowed: tuple[str, ...]
    existing: str | None


@dataclass(frozen=True)
class Candidate:
    label: str
    score: float


@dataclass(frozen=True)
class Decision:
    label: str | None
    reason: str


class ModelClient(Protocol):
    def predict(self, item: Expense) -> tuple[Candidate, ...]:
        """May raise TimeoutError or ModelUnavailable."""
        ...


class ReplayClient:
    def __init__(self, records: dict[Expense, tuple[Candidate, ...] | Exception]):
        self.records = records
        self.calls: list[Expense] = []

    def predict(self, item: Expense) -> tuple[Candidate, ...]:
        self.calls.append(item)
        value = self.records[item]
        if isinstance(value, Exception):
            raise value
        return value
