import unittest

from client import Field, Receipt, ModelUnavailable, ReplayClient
from policy import decide


class PolicyTests(unittest.TestCase):
    def test_partial(self):
        cafe_receipt = Receipt("cafe_receipt", ("currency",))
        client = ReplayClient(
            {
                cafe_receipt: (
                    Field("merchant", " Cafe ", 0.8),
                    Field("total", "7.50", 0.98),
                )
            }
        )
        actual = decide(cafe_receipt, client)
        self.assertEqual(actual, {"merchant": "Cafe", "total": "7.50"})
        self.assertEqual(client.calls, [cafe_receipt])

    def test_locked(self):
        confirmed_receipt = Receipt(
            "confirmed_receipt", ("currency", "merchant", "total")
        )
        client = ReplayClient({})
        actual = decide(confirmed_receipt, client)
        self.assertEqual(actual, {})
        self.assertEqual(client.calls, [])


if __name__ == "__main__":
    unittest.main()
