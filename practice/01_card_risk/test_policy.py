import unittest

from client import Purchase, Decision, ModelUnavailable, ReplayClient
from policy import decide


class PolicyTests(unittest.TestCase):
    def test_small(self):
        x = Purchase("a", 1000, False)
        client = ReplayClient({x: 0.01})
        actual = decide(x, client)
        self.assertEqual(actual, Decision("approve", "cost"))
        self.assertEqual(client.calls, [x])

    def test_frozen(self):
        x = Purchase("b", 500, True)
        client = ReplayClient({})
        actual = decide(x, client)
        self.assertEqual(actual, Decision("decline", "frozen"))
        self.assertEqual(client.calls, [])


if __name__ == "__main__":
    unittest.main()
