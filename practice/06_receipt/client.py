"""Offline model contract. Supply a mapping keyed by immutable request objects."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


class ModelUnavailable(Exception):
    pass


@dataclass(frozen=True)
class Field:
    name: str
    value: str
    confidence: float


@dataclass(frozen=True)
class Receipt:
    id: str
    locked: tuple[str, ...]


class ModelClient(Protocol):
    def predict(self, item: Receipt) -> tuple[Field, ...]:
        """May raise TimeoutError or ModelUnavailable."""
        ...


class ReplayClient:
    def __init__(self, records: dict[Receipt, tuple[Field, ...] | Exception]):
        self.records = records
        self.calls: list[Receipt] = []

    def predict(self, item: Receipt) -> tuple[Field, ...]:
        self.calls.append(item)
        value = self.records[item]
        if isinstance(value, Exception):
            raise value
        return value
