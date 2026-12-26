from __future__ import annotations

from dataclasses import dataclass
from typing import Generic, TypeVar

Response = TypeVar("Response")


@dataclass(frozen=True)
class Guess:
    name: str
    confidence: int


@dataclass(frozen=True)
class Merchant:
    name: str | None
    source: str


class Lookup(Generic[Response]):
    def __init__(self, replies: dict[str, Response | TimeoutError]):
        self.replies = replies
        self.calls: list[str] = []

    def predict(self, descriptor: str) -> Response:
        self.calls.append(descriptor)
        response = self.replies[descriptor]
        if isinstance(response, TimeoutError):
            raise response
        return response
