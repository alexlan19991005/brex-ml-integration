from __future__ import annotations

import unittest

from client import CashFlowClient, Forecast
from reserve import Advice, advise


class ReserveTests(unittest.TestCase):
    def test_ten_percent_risk_uses_the_ninetieth_percentile(self):
        forecast = Forecast(3_000_000, 5_000_000, 8_500_000, 11_000_000)
        client = CashFlowClient({"payroll": forecast})

        result = advise("payroll", 7_000_000, 10, client)

        self.assertEqual(result, Advice("ready", 8_500_000, 1_500_000))
        self.assertEqual(client.calls, ["payroll"])

    def test_existing_balance_can_cover_the_entire_reserve(self):
        client = CashFlowClient({"studio": Forecast(100, 200, 500, 700)})
        self.assertEqual(advise("studio", 800, 7, client), Advice("ready", 700, 0))

    def test_p90_cannot_be_below_the_median(self):
        client = CashFlowClient({"shop": Forecast(100, 400, 300, 500)})
        self.assertEqual(advise("shop", 250, 10, client), Advice("invalid"))
