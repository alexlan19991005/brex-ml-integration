import unittest

from client import Pair, Invoice, Decision, ModelUnavailable, ReplayClient
from policy import decide


class PolicyTests(unittest.TestCase):
    def test_pair(self):
        invoice = Invoice(
            "invoice_new",
            10000,
            ("invoice_new", "payment_02", "payment_02", "payment_01"),
        )
        payment_01, payment_02 = Pair("invoice_new", "payment_01"), Pair(
            "invoice_new", "payment_02"
        )
        client = ReplayClient({payment_01: 0.03, payment_02: 0.03})
        actual = decide(invoice, client)
        self.assertEqual(actual, Decision("review", "payment_01", "risk"))
        self.assertEqual(client.calls, [payment_02, payment_01])

    def test_empty(self):
        self_only_invoice = Invoice("invoice_new", 100, ("invoice_new",))
        client = ReplayClient({})
        actual = decide(self_only_invoice, client)
        self.assertEqual(actual, Decision("pay", None, "clear"))
        self.assertEqual(client.calls, [])


if __name__ == "__main__":
    unittest.main()
