import unittest

from client import Purchase, Decision, ModelUnavailable, ReplayClient
from policy import decide


class PolicyTests(unittest.TestCase):
    def test_small(self):
        lunch = Purchase("lunch", 1000, False)
        client = ReplayClient({lunch: 0.01})
        actual = decide(lunch, client)
        self.assertEqual(actual, Decision("approve", "cost"))
        self.assertEqual(client.calls, [lunch])

    def test_frozen(self):
        frozen_purchase = Purchase("frozen_purchase", 500, True)
        client = ReplayClient({})
        actual = decide(frozen_purchase, client)
        self.assertEqual(actual, Decision("decline", "frozen"))
        self.assertEqual(client.calls, [])

    def test_high_risk(self):
        high_Risk_purchase = Purchase("high_risk_purchase", 1000, False)
        client = ReplayClient({high_Risk_purchase: 0.99})
        actual = decide(high_Risk_purchase, client)
        self.assertEqual(actual, Decision("decline", "cost"))
        self.assertEqual(client.calls, [high_Risk_purchase])
    
    def test_tie_breaking(self):
        tie_purchase = Purchase("tie_purchase", 1000, False)
        client = ReplayClient({tie_purchase: 0.125})
        actual = decide(tie_purchase, client)
        self.assertEqual(actual, Decision("challenge", "cost"))
        self.assertEqual(client.calls, [tie_purchase])

    # Test whether a low-risk purchase just below the restricted threshold is approved, and at the threshold is challenged with reason restricted
    def test_boundary_high_amount_transaction(self):
        boundary_purchase_1 = Purchase("boundary_purchase_1", 99999, False)
        client = ReplayClient({boundary_purchase_1: 0})
        actual1 = decide(boundary_purchase_1, client)
        self.assertEqual(actual1, Decision("approve", "cost"))
        self.assertEqual(client.calls, [boundary_purchase_1])

        boundary_purchase_2 = Purchase("boundary_purchase_2", 100000, False)
        client = ReplayClient({boundary_purchase_2: 0})
        actual2 = decide(boundary_purchase_2, client)
        self.assertEqual(actual2, Decision("challenge", "restricted"))
        self.assertEqual(client.calls, [boundary_purchase_2])

    # Test whether a model timeout triggers challenge with reason offline and is not retried
    def test_model_timeout(self):
        purchase = Purchase("timeout_test", 1000, False)
        client = ReplayClient({purchase: TimeoutError()})
        actual = decide(purchase, client)
        self.assertEqual(actual, Decision("challenge", "offline"))
        self.assertEqual(client.calls, [purchase])

    # Test whether a NaN p_fraud triggers challenge with reason invalid
    def test_invalid_p_fraud_output(self):
        purchase = Purchase("invalid_input_test", 1000, False)
        client = ReplayClient({purchase: float("nan")})
        actual = decide(purchase, client)
        self.assertEqual(actual, Decision("challenge", "invalid"))
        self.assertEqual(client.calls, [purchase])


if __name__ == "__main__":
    unittest.main()
