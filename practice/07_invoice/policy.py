from __future__ import annotations

from client import Invoice, MatchClient


def reconcile(
    invoices: list[Invoice],
    client: MatchClient,
    *,
    repeat: bool = False,
) -> dict[str, str]:
    raise NotImplementedError
