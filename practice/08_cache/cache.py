from __future__ import annotations

from collections.abc import Callable

from client import AccountClient, Query


class AccountCache:
    def __init__(self, client: AccountClient, now: Callable[[], int]):
        self.client = client
        self.now = now
        self.entries: dict[tuple[str, str], tuple[int, str | None]] = {}

    def lookup(self, query: Query) -> str | None:
        key = (query.company, query.merchant)
        timestamp = self.now()
        previous = self.entries.get(key)
        if previous is not None:
            saved_at, account = previous
            if timestamp - saved_at <= 60:
                return account

        try:
            account = self.client.predict(query)
        except TimeoutError:
            account = None

        self.entries[key] = (timestamp, account)
        return account
