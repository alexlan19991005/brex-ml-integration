import unittest

from client import Offer, Application, Decision, ModelUnavailable, ReplayClient
from policy import decide


class PolicyTests(unittest.TestCase):
    # Test principal loss at exactly 3000 is kept, above 3000 is excluded
    def test_principal_loss_threshold(self):
        credit_request = Application("credit_request", 300000)
        client = ReplayClient({credit_request: (Offer(250000, 0.02),)})
        actual = decide(credit_request, client)
        self.assertEqual(actual, Decision(250000, "offer"))
        self.assertEqual(client.calls, [credit_request])

        credit_request = Application("credit_request", 300000)
        client = ReplayClient({credit_request: (Offer(250001, 0.02),)})
        actual = decide(credit_request, client)
        self.assertEqual(actual, Decision(0, "none"))
        self.assertEqual(client.calls, [credit_request])

    # Test PD above 4% is excluded
    def test_pd_threshold(self):
        credit_request = Application("credit_request", 100000)
        client = ReplayClient({credit_request: (Offer(100000, 0.0401),)})
        actual = decide(credit_request, client)
        self.assertEqual(actual, Decision(0, "none"))
        self.assertEqual(client.calls, [credit_request])

    # Test outage returns offline
    def test_outage(self):
        credit_request = Application("credit_request", 100000)
        client = ReplayClient({credit_request: ModelUnavailable()})
        actual = decide(credit_request, client)
        self.assertEqual(actual, Decision(0, "offline"))
        self.assertEqual(client.calls, [credit_request])

    # Test profit tie chooses the smaller limit
    def test_tie_chooses_lower_limit(self):
        credit_request = Application("credit_request", 200000)
        client = ReplayClient(
            {credit_request: (Offer(100000, 0.02), Offer(58000, 0.0))}
        )
        actual = decide(credit_request, client)
        self.assertEqual(actual, Decision(58000, "offer"))
        self.assertEqual(client.calls, [credit_request])


if __name__ == "__main__":
    unittest.main()
