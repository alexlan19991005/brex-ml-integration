from __future__ import annotations

from dataclasses import dataclass

from client import FraudClient, Transaction


@dataclass(frozen=True)
class Report:
    threshold_bps: int
    false_declines: int
    legitimate_count: int
    caught_fraud_cents: int
    total_fraud_cents: int


def select_threshold(
    history: list[Transaction],
    candidates_bps: list[int],
    client: FraudClient,
) -> Report | None:
    """Choose one threshold using labeled payments."""
    raise NotImplementedError


def should_decline(
    transaction_id: str, threshold_bps: int, client: FraudClient
) -> bool:
    """Apply an already chosen threshold to a new payment."""
    raise NotImplementedError


def validate_threshold(
    holdout: list[Transaction], threshold_bps: int, client: FraudClient
) -> bool:
    """Change request only. Check the frozen threshold on a later sample."""
    raise NotImplementedError
