import unittest

from client import Pair, Invoice, Decision, ModelUnavailable, ReplayClient
from policy import decide


class PolicyTests(unittest.TestCase):
    def test_pair(self):
        x = Invoice("n", 10000, ("n", "b", "b", "a"))
        a, b = Pair("n", "a"), Pair("n", "b")
        client = ReplayClient({a: .03, b: .03})
        actual = decide(x, client)
        self.assertEqual(actual, Decision("review", "a", "risk"))
        self.assertEqual(client.calls, [b, a])

    def test_empty(self):
        x = Invoice("n", 100, ("n",))
        client = ReplayClient({})
        actual = decide(x, client)
        self.assertEqual(actual, Decision("pay", None, "clear"))
        self.assertEqual(client.calls, [])


if __name__ == "__main__":
    unittest.main()
