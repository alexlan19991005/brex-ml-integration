import unittest

from client import Claim, Decision, ModelUnavailable, ReplayClient
from policy import decide


class PolicyTests(unittest.TestCase):
    def test_sample(self):
        x = Claim("a", False)
        y = Claim("b", True)
        client = ReplayClient({x: .01})
        actual = decide([x, y], 10000, client)
        self.assertEqual(actual, [Decision("a", "review", "audit"), Decision("b", "approve", "exempt")])
        self.assertEqual(client.calls, [x])

    def test_risk(self):
        x = Claim("x", False)
        client = ReplayClient({x: .05})
        actual = decide([x], 0, client)
        self.assertEqual(actual, [Decision("x", "review", "risk")])
        self.assertEqual(client.calls, [x])


if __name__ == "__main__":
    unittest.main()
