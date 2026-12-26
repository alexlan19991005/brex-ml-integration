from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256


@dataclass(frozen=True)
class Claim:
    company: str
    claim_id: str
    exempt: bool = False


@dataclass(frozen=True)
class Result:
    claim: Claim
    reason: str


def audit_bucket(claim: Claim) -> int:
    key = f"{claim.company}/{claim.claim_id}".encode("utf-8")
    return int(sha256(key).hexdigest()[:8], 16) % 10_000


class RiskClient:
    def __init__(self, scores: dict[Claim, float | TimeoutError]):
        self.scores = scores
        self.calls: list[Claim] = []

    def predict(self, claim: Claim) -> float:
        self.calls.append(claim)
        score = self.scores[claim]
        if isinstance(score, TimeoutError):
            raise score
        return score
