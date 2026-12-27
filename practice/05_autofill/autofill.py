from __future__ import annotations

from dataclasses import dataclass

from client import CategoryClient


@dataclass(frozen=True)
class Recommendation:
    action: str
    accounts: tuple[str, ...]


def recommend(
    expense_id: str,
    account_by_label: dict[str, str],
    client: CategoryClient,
    *,
    sensitive_accounts: frozenset[str] = frozenset(),
) -> Recommendation:
    """Choose what the employee sees in the expense form."""
    raise NotImplementedError
