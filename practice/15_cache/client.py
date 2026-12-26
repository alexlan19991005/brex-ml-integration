from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Query:
    company: str
    merchant: str
    model_version: str


class AccountClient:
    def __init__(self, replies: dict[Query, str | TimeoutError]):
        self.replies = replies
        self.calls: list[Query] = []

    def predict(self, query: Query) -> str:
        self.calls.append(query)
        reply = self.replies[query]
        if isinstance(reply, TimeoutError):
            raise reply
        return reply
