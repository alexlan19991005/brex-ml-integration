from __future__ import annotations

import unittest

from client import FraudClient, Transaction
from evaluate import Report, select_threshold, should_decline


class ThresholdTests(unittest.TestCase):
    def test_choose_the_most_fraud_dollars_within_the_limit(self):
        history = [
            Transaction("stolen_card", 10_000, True),
            Transaction("fake_shop", 200_000, True),
            Transaction("hotel", 50_000, False),
            Transaction("train", 7000, False),
        ]
        scores = {"stolen_card": 9500, "fake_shop": 6500, "hotel": 8000, "train": 5000}
        for index in range(48):
            payment_id = f"ordinary_{index}"
            history.append(Transaction(payment_id, 1000, False))
            scores[payment_id] = 100

        client = FraudClient(scores)
        result = select_threshold(history, [9000, 5000, 6500], client)

        self.assertEqual(result, Report(6500, 1, 50, 210_000, 210_000))
        self.assertCountEqual(client.calls, [row.transaction_id for row in history])

    def test_no_candidate_meets_the_limit(self):
        history = [Transaction("hotel", 5000, False)]
        client = FraudClient({"hotel": 9000})
        self.assertIsNone(select_threshold(history, [8000], client))

    def test_live_payment_at_the_cutoff_is_declined(self):
        client = FraudClient({"new_payment": 6500})
        self.assertTrue(should_decline("new_payment", 6500, client))
        self.assertEqual(client.calls, ["new_payment"])
