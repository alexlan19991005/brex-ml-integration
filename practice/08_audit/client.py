"""Offline model contract. Supply a mapping keyed by immutable request objects."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


class ModelUnavailable(Exception):
    pass


@dataclass(frozen=True)
class Claim:
    id: str
    exempt: bool


@dataclass(frozen=True)
class Decision:
    id: str
    action: str
    reason: str


class ModelClient(Protocol):
    def predict(self, item: Claim) -> float:
        """May raise TimeoutError or ModelUnavailable."""
        ...


class ReplayClient:
    def __init__(self, records: dict[Claim, float | Exception]):
        self.records = records
        self.calls: list[Claim] = []

    def predict(self, item: Claim) -> float:
        self.calls.append(item)
        value = self.records[item]
        if isinstance(value, Exception):
            raise value
        return value
