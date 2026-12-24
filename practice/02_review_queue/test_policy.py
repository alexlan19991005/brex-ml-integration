import unittest

from client import Transfer, ModelUnavailable, ReplayClient
from policy import decide


class PolicyTests(unittest.TestCase):
    def test_savings(self):
        small_transfer = Transfer("small_transfer", 1000, False)
        large_transfer = Transfer("large_transfer", 5000, False)
        client = ReplayClient({small_transfer: 0.5, large_transfer: 0.2})
        actual = decide([small_transfer, large_transfer], 1, client)
        self.assertEqual(actual, ("large_transfer",))
        self.assertEqual(client.calls, [small_transfer, large_transfer])

    def test_zero(self):
        small_transfer = Transfer("small_transfer", 1000, False)
        client = ReplayClient({})
        actual = decide([small_transfer], 0, client)
        self.assertEqual(actual, ())
        self.assertEqual(client.calls, [])


if __name__ == "__main__":
    unittest.main()
