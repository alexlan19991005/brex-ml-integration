import unittest

from client import Claim, Decision, ModelUnavailable, ReplayClient
from policy import decide


class PolicyTests(unittest.TestCase):
    def test_sample(self):
        meal_claim = Claim("meal_claim", False)
        exempt_claim = Claim("exempt_claim", True)
        client = ReplayClient({meal_claim: 0.01})
        actual = decide([meal_claim, exempt_claim], 10000, client)
        self.assertEqual(
            actual,
            [
                Decision("meal_claim", "review", "audit"),
                Decision("exempt_claim", "approve", "exempt"),
            ],
        )
        self.assertEqual(client.calls, [meal_claim])

    def test_risk(self):
        high_risk_claim = Claim("high_risk_claim", False)
        client = ReplayClient({high_risk_claim: 0.05})
        actual = decide([high_risk_claim], 0, client)
        self.assertEqual(actual, [Decision("high_risk_claim", "review", "risk")])
        self.assertEqual(client.calls, [high_risk_claim])


if __name__ == "__main__":
    unittest.main()
