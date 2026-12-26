from __future__ import annotations

import unittest

from batch import categorize
from client import BatchClient, Prediction


class BatchTests(unittest.TestCase):
    def test_reply_order_does_not_follow_expense_order(self):
        client = BatchClient(
            [(Prediction("metro", "Travel"), Prediction("cafe", "Meals"))]
        )
        actual = categorize(["cafe", "metro", "cafe"], client)
        self.assertEqual(actual, ["Meals", "Travel", "Meals"])
        self.assertEqual(client.calls, [("cafe", "metro")])

    def test_timeout_does_not_discard_the_next_batch(self):
        client = BatchClient([TimeoutError(), (Prediction("inn", "Hotel"),)])
        actual = categorize(["rail", "taxi", "bus", "inn"], client)
        self.assertEqual(actual, [None, None, None, "Hotel"])
        self.assertEqual(client.calls, [("rail", "taxi", "bus"), ("inn",)])

    def test_empty_upload_makes_no_requests(self):
        client = BatchClient([])
        self.assertEqual(categorize([], client), [])
        self.assertEqual(client.calls, [])
