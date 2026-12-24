import unittest

from client import Purchase, Decision, ModelUnavailable, ReplayClient
from policy import decide


class PolicyTests(unittest.TestCase):
    def test_small(self):
        lunch = Purchase("lunch", 1000, False)
        client = ReplayClient({lunch: 0.01})
        actual = decide(lunch, client)
        self.assertEqual(actual, Decision("approve", "cost"))
        self.assertEqual(client.calls, [lunch])

    def test_frozen(self):
        frozen_purchase = Purchase("frozen_purchase", 500, True)
        client = ReplayClient({})
        actual = decide(frozen_purchase, client)
        self.assertEqual(actual, Decision("decline", "frozen"))
        self.assertEqual(client.calls, [])


if __name__ == "__main__":
    unittest.main()
