import unittest

from client import Expense, Candidate, Decision, ModelUnavailable, ReplayClient
from policy import decide


class PolicyTests(unittest.TestCase):
    def test_duplicate(self):
        uncategorized_expense = Expense("uncategorized_expense", ("Food", "Taxi"), None)
        client = ReplayClient(
            {
                uncategorized_expense: (
                    Candidate("Food", 0.8),
                    Candidate("Food", 0.79),
                    Candidate("Taxi", 0.7),
                )
            }
        )
        actual = decide(uncategorized_expense, client)
        self.assertEqual(actual, Decision("Food", "suggest"))
        self.assertEqual(client.calls, [uncategorized_expense])

    def test_manual(self):
        manual_expense = Expense("manual_expense", (), "Taxi")
        client = ReplayClient({})
        actual = decide(manual_expense, client)
        self.assertEqual(actual, Decision("Taxi", "existing"))
        self.assertEqual(client.calls, [])


if __name__ == "__main__":
    unittest.main()
