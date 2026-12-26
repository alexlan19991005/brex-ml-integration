from __future__ import annotations

import unittest

from adapter import Comparison, compare
from client import ClassScores, LegacyScore, ModelClient


class MigrationTests(unittest.TestCase):
    def test_same_prediction_in_different_units(self):
        live = ModelClient({"wire": LegacyScore(125)})
        shadow = ModelClient(
            {"wire": ClassScores(("fraud", "legit"), ("0.0125", "0.9875"))}
        )
        self.assertEqual(compare("wire", live, shadow), Comparison(125, 125, "same"))

    def test_shadow_timeout_cannot_replace_live_prediction(self):
        live = ModelClient({"wire": LegacyScore(700)})
        shadow = ModelClient({"wire": TimeoutError()})
        self.assertEqual(
            compare("wire", live, shadow), Comparison(700, None, "offline")
        )

    def test_live_failure_skips_shadow(self):
        live = ModelClient({"wire": TimeoutError()})
        shadow = ModelClient({})
        with self.assertRaises(TimeoutError):
            compare("wire", live, shadow)
        self.assertEqual(shadow.calls, [])
