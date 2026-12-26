from __future__ import annotations

import unittest

from client import Invoice, MatchClient
from policy import reconcile


class MatchingTests(unittest.TestCase):
    def test_two_invoices_want_the_same_payment(self):
        invoices = [
            Invoice("rent", ("wire", "check")),
            Invoice("supplies", ("wire",)),
        ]
        client = MatchClient(
            {
                ("rent", "wire"): 92,
                ("rent", "check"): 85,
                ("supplies", "wire"): 98,
            }
        )
        self.assertEqual(reconcile(invoices, client), {"supplies": "wire"})
        self.assertEqual(len(client.calls), 3)

    def test_equal_scores_need_human_review(self):
        client = MatchClient({("rent", "wire"): 95, ("rent", "check"): 95})
        self.assertEqual(reconcile([Invoice("rent", ("wire", "check"))], client), {})

    def test_repeated_candidate_counts_once(self):
        client = MatchClient({("rent", "wire"): 80})
        self.assertEqual(
            reconcile([Invoice("rent", ("wire", "wire"))], client), {"rent": "wire"}
        )
        self.assertEqual(client.calls, [("rent", "wire")])
