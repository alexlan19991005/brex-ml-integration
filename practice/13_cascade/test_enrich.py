from __future__ import annotations

import unittest

from client import Guess, Lookup, Merchant
from enrich import enrich_statement


class MerchantTests(unittest.TestCase):
    def test_confident_guess_never_goes_to_paid_service(self):
        local = Lookup({"SQ CAFE": Guess("Corner Cafe", 90)})
        paid = Lookup({})
        actual = enrich_statement(["SQ CAFE"], local, paid, 1)
        self.assertEqual(actual, [Merchant("Corner Cafe", "local")])
        self.assertEqual(paid.calls, [])

    def test_paid_timeout_spends_the_only_call(self):
        local = Lookup({"CAB": TimeoutError(), "INN": Guess("Maybe Inn", 70)})
        paid = Lookup({"CAB": TimeoutError()})
        actual = enrich_statement(["CAB", "CAB", "INN"], local, paid, 1)
        self.assertEqual(
            actual, [Merchant(None, "offline")] * 2 + [Merchant(None, "budget")]
        )
        self.assertEqual(local.calls, ["CAB", "INN"])
        self.assertEqual(paid.calls, ["CAB"])
