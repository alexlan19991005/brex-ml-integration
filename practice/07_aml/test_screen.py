from __future__ import annotations

import unittest

from client import AnomalyClient
from screen import Screening, screen


class ScreeningTests(unittest.TestCase):
    def test_the_same_score_has_different_meanings_for_two_groups(self):
        history = {
            "small": [40.0] * 99 + [90.0],
            "enterprise": [60.0] * 80 + [110.0] * 20,
        }
        client = AnomalyClient({"payroll": 85.0, "supplier": 85.0})

        small = screen("payroll", "small", history, client)
        enterprise = screen("supplier", "enterprise", history, client)

        self.assertEqual(small, Screening("review", 99, 100))
        self.assertEqual(enterprise, Screening("routine", 80, 100))

    def test_equal_scores_do_not_count_as_lower(self):
        history = {"retail": [85.0] * 5 + [30.0] * 95}
        client = AnomalyClient({"rent": 85.0})
        result = screen("rent", "retail", history, client)
        self.assertEqual(result, Screening("watch", 95, 100))

    def test_a_new_group_cannot_borrow_another_groups_history(self):
        client = AnomalyClient({})
        result = screen("rent", "new", {"retail": [20.0] * 200}, client)
        self.assertEqual(result, Screening("insufficient", None, 0))
        self.assertEqual(client.calls, [])
