import unittest

from client import Expense, Candidate, Decision, ModelUnavailable, ReplayClient
from policy import decide


class PolicyTests(unittest.TestCase):
    def test_duplicate(self):
        x = Expense("a", ("Food", "Taxi"), None)
        client = ReplayClient({x: (Candidate("Food", .8), Candidate("Food", .79), Candidate("Taxi", .7))})
        actual = decide(x, client)
        self.assertEqual(actual, Decision("Food", "suggest"))
        self.assertEqual(client.calls, [x])

    def test_manual(self):
        x = Expense("b", (), "Taxi")
        client = ReplayClient({})
        actual = decide(x, client)
        self.assertEqual(actual, Decision("Taxi", "existing"))
        self.assertEqual(client.calls, [])


if __name__ == "__main__":
    unittest.main()
