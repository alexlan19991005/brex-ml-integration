from __future__ import annotations

from client import CategoryClient, Suggestion


def suggest_accounts(
    expense_id: str,
    account_by_label: dict[str, str],
    client: CategoryClient,
    *,
    closed_accounts: frozenset[str] = frozenset(),
) -> list[Suggestion]:
    raise NotImplementedError
