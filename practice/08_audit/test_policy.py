from __future__ import annotations

import unittest

from client import Claim, Result, RiskClient, audit_bucket
from policy import audit_claims


class AuditTests(unittest.TestCase):
    def test_companies_can_reuse_claim_ids(self):
        hotel = Claim("North", "42")
        taxi = Claim("South", "42")
        client = RiskClient({hotel: 0.20, taxi: 0.01})
        actual = audit_claims([hotel, taxi], 0, client)
        self.assertEqual(actual, [Result(hotel, "risk"), Result(taxi, "approve")])

    def test_risk_review_takes_priority_over_spot_check(self):
        lunch = Claim("North", "lunch")
        client = RiskClient({lunch: 0.05})
        self.assertEqual(audit_claims([lunch], 10_000, client), [Result(lunch, "risk")])

    def test_rate_ends_just_before_the_matching_bucket(self):
        travel = Claim("North", "travel")
        client = RiskClient({travel: 0.01})
        actual = audit_claims([travel], audit_bucket(travel), client)
        self.assertEqual(actual, [Result(travel, "approve")])
