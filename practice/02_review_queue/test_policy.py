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

    # test large failure can be popped up as the 1st one
    def test_large_amount_failure(self):
        transfer1 = Transfer("transfer1", 50000, False)
        client = ReplayClient({transfer1: ModelUnavailable()})
        actual = decide([transfer1], 1, client)
        self.assertEqual(actual, ("transfer1",))
        self.assertEqual(client.calls, [transfer1])

        transfer2 = Transfer("transfer2", 49999, False)
        client = ReplayClient({transfer2: ModelUnavailable()})
        actual = decide([transfer2], 1, client)
        self.assertEqual(actual, ())
        self.assertEqual(client.calls, [transfer2])

    # test order sorted correctly 
    def test_review_order(self):
        small_transfer = Transfer("small_transfer", 4000, False)
        large_transfer = Transfer("large_transfer", 5000, False)
        client = ReplayClient({small_transfer: 0.5, large_transfer: 0.5})
        actual = decide([small_transfer, large_transfer], 2, client)
        self.assertEqual(actual, ("large_transfer", "small_transfer"))
        self.assertEqual(client.calls, [small_transfer, large_transfer])


    # test failure are handled properly
    def test_unavailable_model(self):
        transfer = Transfer("transfer", 1000, False)
        client = ReplayClient({transfer: ModelUnavailable()})
        actual = decide([transfer], 1, client)
        self.assertEqual(actual, ())
        self.assertEqual(client.calls, [transfer])

    def test_timeout_model(self):
        transfer = Transfer("transfer", 1000, False)
        client = ReplayClient({transfer: TimeoutError()})
        actual = decide([transfer], 1, client)
        self.assertEqual(actual, ())
        self.assertEqual(client.calls, [transfer])

if __name__ == "__main__":
    unittest.main()
