import unittest

from client import Transfer, ModelUnavailable, ReplayClient
from policy import decide


class PolicyTests(unittest.TestCase):
    def test_savings(self):
        a = Transfer("a", 1000, False)
        b = Transfer("b", 5000, False)
        client = ReplayClient({a: 0.5, b: 0.2})
        actual = decide([a, b], 1, client)
        self.assertEqual(actual, ("b",))
        self.assertEqual(client.calls, [a, b])

    def test_zero(self):
        a = Transfer("a", 1000, False)
        client = ReplayClient({})
        actual = decide([a], 0, client)
        self.assertEqual(actual, ())
        self.assertEqual(client.calls, [])


if __name__ == "__main__":
    unittest.main()
