"""Offline model contract. Supply a mapping keyed by immutable request objects."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


class ModelUnavailable(Exception):
    pass


@dataclass(frozen=True)
class Transfer:
    id: str
    cents: int
    recovered: bool


class ModelClient(Protocol):
    def predict(self, item: Transfer) -> float:
        """May raise TimeoutError or ModelUnavailable."""
        ...


class ReplayClient:
    def __init__(self, records: dict[Transfer, float | Exception]):
        self.records = records
        self.calls: list[Transfer] = []

    def predict(self, item: Transfer) -> float:
        self.calls.append(item)
        value = self.records[item]
        if isinstance(value, Exception):
            raise value
        return value
