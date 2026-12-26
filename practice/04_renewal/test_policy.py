import unittest

from client import Account, Decision, ModelUnavailable, ReplayClient
from policy import decide


class PolicyTests(unittest.TestCase):
    def test_stale(self):
        stale_account = Account("stale_account", 10000, 0, None, 8)
        client = ReplayClient({})
        actual = decide(stale_account, client)
        self.assertEqual(actual, Decision(10000, "stale"))
        self.assertEqual(client.calls, [])

    def test_model_invalid_or_unavailable(self):
        timeout_account = Account("timeout_account", 10000, 0, None, 0)
        client = ReplayClient({timeout_account: TimeoutError()})
        actual = decide(timeout_account, client)
        self.assertEqual(actual, Decision(10000, "offline"))
        self.assertEqual(client.calls, [timeout_account])
        unavail_account = Account("unavail_account", 10000, 0, None, 0)
        client = ReplayClient({unavail_account: ModelUnavailable()})
        actual = decide(unavail_account, client)
        self.assertEqual(actual, Decision(10000, "offline"))
        self.assertEqual(client.calls, [unavail_account])

    def test_model_reject_regular(self):
        prev_curr_flag_account = Account("prev_curr_flag_account", 10000, 0, 0.09, 0)
        prev_only_flag_account = Account("prev_only_flag_account", 10000, 0, 0.09, 0)
        curr_only_flag_account = Account("curr_only_flag_account", 10000, 0, 0.07, 0)
        client1 = ReplayClient({prev_curr_flag_account: 0.09})
        client2 = ReplayClient({prev_only_flag_account: 0.07})
        client3 = ReplayClient({curr_only_flag_account: 0.09})
        actual_prev_curr_flag_account = decide(prev_curr_flag_account, client1)
        actual_prev_only_flag_account = decide(prev_only_flag_account, client2)
        actual_curr_only_flag_account = decide(curr_only_flag_account, client3)

        self.assertEqual(actual_prev_curr_flag_account, Decision(8000, "cut"))
        self.assertEqual(client1.calls, [prev_curr_flag_account])

        self.assertEqual(actual_prev_only_flag_account, Decision(10000, "hold"))
        self.assertEqual(client2.calls, [prev_only_flag_account])

        self.assertEqual(actual_curr_only_flag_account, Decision(10000, "hold"))
        self.assertEqual(client3.calls, [curr_only_flag_account])

    def test_invalid_model_output(self):
        inval_output_acct = Account("inval_output_acct", 10000, 0, None, 0)
        client = ReplayClient({inval_output_acct: 1.01})
        actual = decide(inval_output_acct, client)
        self.assertEqual(actual, Decision(10000, "invalid"))
        self.assertEqual(client.calls, [inval_output_acct])

        inval_output_acct2 = Account("inval_output_acct2", 10000, 0, None, 0)
        client = ReplayClient({inval_output_acct2: -0.01})
        actual = decide(inval_output_acct2, client)
        self.assertEqual(actual, Decision(10000, "invalid"))
        self.assertEqual(client.calls, [inval_output_acct2])

        inval_output_acct3 = Account("inval_output_acct3", 10000, 0, None, 0)
        client = ReplayClient({inval_output_acct3: float('-inf')})
        actual = decide(inval_output_acct3, client)
        self.assertEqual(actual, Decision(10000, "invalid"))
        self.assertEqual(client.calls, [inval_output_acct3])
    
    def test_model_reject_urgent(self):
        flag_account1 = Account("flag_account1", 10000, 0, 0.21, 0)
        flag_account2 = Account("flag_account2", 10000, 0, 0.0, 0)
        flag_account3 = Account("flag_account3", 10000, 0, 0.21, 0)
        client1 = ReplayClient({flag_account1: 0.21})
        client2 = ReplayClient({flag_account2: 0.21})
        client3 = ReplayClient({flag_account3: 0.19})
        actual_flag_account1 = decide(flag_account1, client1)
        actual_flag_account2 = decide(flag_account2, client2)
        actual_flag_account3 = decide(flag_account3, client3)

        self.assertEqual(actual_flag_account1, Decision(5000, "urgent"))
        self.assertEqual(client1.calls, [flag_account1])

        self.assertEqual(actual_flag_account2, Decision(5000, "urgent"))
        self.assertEqual(client2.calls, [flag_account2])

        self.assertEqual(actual_flag_account3, Decision(8000, "cut"))
        self.assertEqual(client3.calls, [flag_account3])

    def test_cut_follows_outstanding_balance(self):
        flag_account1 = Account("flag_account1", 10000, 6000, 0.21, 0)
        flag_account2 = Account("flag_account2", 10000, 4000, 0.0, 0)
        flag_account3 = Account("flag_account3", 10000, 9000, 0.21, 0)
        client1 = ReplayClient({flag_account1: 0.21})
        client2 = ReplayClient({flag_account2: 0.21})
        client3 = ReplayClient({flag_account3: 0.19})
        actual_flag_account1 = decide(flag_account1, client1)
        actual_flag_account2 = decide(flag_account2, client2)
        actual_flag_account3 = decide(flag_account3, client3)

        self.assertEqual(actual_flag_account1, Decision(6000, "urgent"))
        self.assertEqual(client1.calls, [flag_account1])

        self.assertEqual(actual_flag_account2, Decision(5000, "urgent"))
        self.assertEqual(client2.calls, [flag_account2])

        self.assertEqual(actual_flag_account3, Decision(9000, "cut"))
        self.assertEqual(client3.calls, [flag_account3])

if __name__ == "__main__":
    unittest.main()
