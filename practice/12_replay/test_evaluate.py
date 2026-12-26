from __future__ import annotations

import unittest

from client import Outcome, SnapshotClient
from evaluate import Report, replay


class ReplayTests(unittest.TestCase):
    def test_two_policies_share_one_set_of_predictions(self):
        transfers = [
            Outcome("rent", 1, 8000, True),
            Outcome("taxi", 2, 500, False),
            Outcome("meal", 3, 200, True),
        ]
        client = SnapshotClient({"rent": 90, "taxi": 75, "meal": 30})

        reports = replay(transfers, 33, [75, 90], client)

        self.assertEqual(
            reports, [Report(75, 2, 8000, 200, 0), Report(90, 1, 8000, 200, 0)]
        )
        self.assertEqual(client.calls, ["rent", "taxi", "meal"])

    def test_a_known_early_outcome_is_still_too_recent(self):
        client = SnapshotClient({})
        recent = Outcome("rent", 71, 4000, True)
        self.assertEqual(replay([recent], 100, [80], client), [Report(80, 0, 0, 0, 0)])
        self.assertEqual(client.calls, [])
