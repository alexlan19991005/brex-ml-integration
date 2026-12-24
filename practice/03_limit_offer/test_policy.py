import unittest

from client import Offer, Application, Decision, ModelUnavailable, ReplayClient
from policy import decide


class PolicyTests(unittest.TestCase):
    def test_choice(self):
        credit_request = Application("credit_request", 100000)
        client = ReplayClient(
            {credit_request: (Offer(50000, 0.01), Offer(100000, 0.04))}
        )
        actual = decide(credit_request, client)
        self.assertEqual(actual, Decision(50000, "offer"))
        self.assertEqual(client.calls, [credit_request])

    def test_outage(self):
        offline_request = Application("offline_request", 50000)
        client = ReplayClient({offline_request: ModelUnavailable()})
        actual = decide(offline_request, client)
        self.assertEqual(actual, Decision(0, "offline"))
        self.assertEqual(client.calls, [offline_request])


if __name__ == "__main__":
    unittest.main()
