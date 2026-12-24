"""Offline model contract. Supply a mapping keyed by immutable request objects."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


class ModelUnavailable(Exception):
    pass


@dataclass(frozen=True)
class Pair:
    new_id: str
    old_id: str


@dataclass(frozen=True)
class Invoice:
    id: str
    cents: int
    prior_ids: tuple[str, ...]


@dataclass(frozen=True)
class Decision:
    action: str
    match: str | None
    reason: str


class ModelClient(Protocol):
    def predict(self, item: Pair) -> float:
        """May raise TimeoutError or ModelUnavailable."""
        ...


class ReplayClient:
    def __init__(self, records: dict[Pair, float | Exception]):
        self.records = records
        self.calls: list[Pair] = []

    def predict(self, item: Pair) -> float:
        self.calls.append(item)
        value = self.records[item]
        if isinstance(value, Exception):
            raise value
        return value
