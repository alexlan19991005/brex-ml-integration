import unittest

from client import Account, Decision, ModelUnavailable, ReplayClient
from policy import decide


class PolicyTests(unittest.TestCase):
    def test_cut(self):
        account_with_balance = Account("account_with_balance", 10000, 8500, 0.09, 2)
        client = ReplayClient({account_with_balance: 0.08})
        actual = decide(account_with_balance, client)
        self.assertEqual(actual, Decision(8500, "cut"))
        self.assertEqual(client.calls, [account_with_balance])

    def test_stale(self):
        stale_account = Account("stale_account", 10000, 0, None, 8)
        client = ReplayClient({})
        actual = decide(stale_account, client)
        self.assertEqual(actual, Decision(10000, "stale"))
        self.assertEqual(client.calls, [])


if __name__ == "__main__":
    unittest.main()
