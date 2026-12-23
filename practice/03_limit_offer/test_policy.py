import unittest

from client import Offer, Application, Decision, ModelUnavailable, ReplayClient
from policy import decide


class PolicyTests(unittest.TestCase):
    def test_choice(self):
        x = Application("a", 100000)
        client = ReplayClient({x: (Offer(50000, 0.01), Offer(100000, 0.04))})
        actual = decide(x, client)
        self.assertEqual(actual, Decision(50000, "offer"))
        self.assertEqual(client.calls, [x])

    def test_outage(self):
        x = Application("b", 50000)
        client = ReplayClient({x: ModelUnavailable()})
        actual = decide(x, client)
        self.assertEqual(actual, Decision(0, "offline"))
        self.assertEqual(client.calls, [x])


if __name__ == "__main__":
    unittest.main()
