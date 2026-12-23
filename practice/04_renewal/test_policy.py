import unittest

from client import Account, Decision, ModelUnavailable, ReplayClient
from policy import decide


class PolicyTests(unittest.TestCase):
    def test_cut(self):
        x = Account("a", 10000, 8500, 0.09, 2)
        client = ReplayClient({x: 0.08})
        actual = decide(x, client)
        self.assertEqual(actual, Decision(8500, "cut"))
        self.assertEqual(client.calls, [x])

    def test_stale(self):
        x = Account("b", 10000, 0, None, 8)
        client = ReplayClient({})
        actual = decide(x, client)
        self.assertEqual(actual, Decision(10000, "stale"))
        self.assertEqual(client.calls, [])


if __name__ == "__main__":
    unittest.main()
