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

    def test_tie_prefers_challenge(self):
        x = Purchase("c", 1000, False)
        client = ReplayClient({x: 0.125})
        self.assertEqual(decide(x, client), Decision("challenge", "cost"))
        self.assertEqual(client.calls, [x])

    def test_high_risk_declines(self):
        x = Purchase("d", 10000, False)
        client = ReplayClient({x: 0.9})
        self.assertEqual(decide(x, client), Decision("decline", "cost"))
        self.assertEqual(client.calls, [x])

    def test_timeout_offline(self):
        x = Purchase("e", 10000, False)
        client = ReplayClient({x: TimeoutError()})
        self.assertEqual(decide(x, client), Decision("challenge", "offline"))
        self.assertEqual(client.calls, [x])

    def test_invalid_score(self):
        x = Purchase("f", 10000, False)
        client = ReplayClient({x: float("nan")})
        self.assertEqual(decide(x, client), Decision("challenge", "invalid"))
        self.assertEqual(client.calls, [x])

    def test_restricted_boundary(self):
        x = Purchase("g", 100000, False)
        client = ReplayClient({x: 0.0})
        self.assertEqual(decide(x, client), Decision("challenge", "restricted"))
        y = Purchase("h", 99999, False)
        client2 = ReplayClient({y: 0.0})
        self.assertEqual(decide(y, client2), Decision("approve", "cost"))


if __name__ == "__main__":
    unittest.main()
