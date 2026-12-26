from __future__ import annotations

from client import Guess, Lookup, Merchant


def enrich_statement(
    descriptors: list[str],
    local: Lookup[Guess],
    paid: Lookup[str | None],
    budget: int,
    *,
    overrides: dict[str, str] | None = None,
) -> list[Merchant]:
    raise NotImplementedError
