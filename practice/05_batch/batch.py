from __future__ import annotations

from client import BatchClient


def categorize(
    vendor_ids: list[str],
    client: BatchClient,
    *,
    retry_missing: bool = False,
) -> list[str | None]:
    raise NotImplementedError
