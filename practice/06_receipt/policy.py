from __future__ import annotations

from client import Cell, ReceiptClient


def build_patch(
    image_id: str,
    at_upload: dict[str, Cell],
    current: dict[str, Cell],
    client: ReceiptClient,
) -> dict[str, str]:
    raise NotImplementedError
