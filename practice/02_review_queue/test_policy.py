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

    def test_zero_savings_excluded(self):
        a = Transfer("a", 1000, False)
        client = ReplayClient({a: 0.25})
        self.assertEqual(decide([a], 1, client), ())
        b = Transfer("b", 1000, False)
        client2 = ReplayClient({b: 0.251})
        self.assertEqual(decide([b], 1, client2), ("b",))

    def test_recovered_bypass(self):
        a = Transfer("a", 1000, True)
        client = ReplayClient({})
        self.assertEqual(decide([a], 1, client), ())
        self.assertEqual(client.calls, [])

    def test_tie_by_id(self):
        b = Transfer("b", 5000, False)
        a = Transfer("a", 5000, False)
        client = ReplayClient({a: 0.5, b: 0.5})
        self.assertEqual(decide([b, a], 2, client), ("a", "b"))

    def test_small_timeout_excluded(self):
        a = Transfer("a", 1000, False)
        b = Transfer("b", 5000, False)
        client = ReplayClient({a: TimeoutError(), b: 0.5})
        self.assertEqual(decide([a, b], 2, client), ("b",))
        self.assertEqual(client.calls, [a, b])

    def test_big_failure_reserved_first(self):
        a = Transfer("a", 60000, False)
        b = Transfer("b", 5000, False)
        client = ReplayClient({a: TimeoutError(), b: 0.5})
        self.assertEqual(decide([a, b], 2, client), ("a", "b"))


if __name__ == "__main__":
    unittest.main()
