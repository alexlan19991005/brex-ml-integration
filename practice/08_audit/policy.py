from __future__ import annotations

from client import Claim, Result, RiskClient, audit_bucket


def audit_claims(
    claims: list[Claim], rate_bps: int, client: RiskClient
) -> list[Result]:
    # This deployed version is under investigation. Keep the public interface.
    if not 0 <= rate_bps <= 10_000:
        raise ValueError("invalid sampling rate")

    results = []
    prior_reasons: dict[str, str] = {}
    for claim in claims:
        if claim.exempt:
            results.append(Result(claim, "exempt"))
            continue

        if claim.claim_id in prior_reasons:
            results.append(Result(claim, prior_reasons[claim.claim_id]))
            continue

        try:
            risk = client.predict(claim)
        except TimeoutError:
            continue

        if risk >= 0.05:
            reason = "risk"
        elif audit_bucket(claim) <= rate_bps:
            reason = "audit"
        else:
            reason = "approve"

        prior_reasons[claim.claim_id] = reason
        results.append(Result(claim, reason))

    return results
