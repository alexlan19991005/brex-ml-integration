from __future__ import annotations

import unittest

from client import Attempt, Features, VelocityClient
from features import flag_attempts


class FeatureTests(unittest.TestCase):
    def test_window_includes_the_left_edge_and_excludes_now(self):
        attempts = [
            Attempt("travel", 0, 300),
            Attempt("travel", 10, 700),
            Attempt("travel", 11, 900),
        ]
        client = VelocityClient({Features(1, 300): True})

        self.assertEqual(flag_attempts(attempts, client), [False, True, False])
        self.assertEqual(
            client.calls, [Features(0, 0), Features(1, 300), Features(1, 700)]
        )

    def test_same_minute_attempts_cannot_see_each_other(self):
        attempts = [
            Attempt("meal", 1, 500),
            Attempt("meal", 1, 600),
            Attempt("meal", 2, 200),
        ]
        client = VelocityClient({})
        flag_attempts(attempts, client)
        self.assertEqual(
            client.calls, [Features(0, 0), Features(0, 0), Features(2, 1100)]
        )
