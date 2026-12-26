from __future__ import annotations

import unittest

from alerts import CashAlerts
from client import Alert, ForecastClient, Update


class AlertTests(unittest.TestCase):
    def test_one_message_per_shortfall(self):
        first, second, third = [Update("Cafe", version) for version in (1, 2, 3)]
        client = ForecastClient({first: -500, second: -800, third: 0})
        alerts = CashAlerts(client)
        self.assertEqual(alerts.receive(first), Alert("Cafe", 1, "open"))
        self.assertIsNone(alerts.receive(second))
        self.assertEqual(alerts.receive(third), Alert("Cafe", 3, "resolve"))

    def test_late_and_duplicate_events_do_not_call_the_client(self):
        recent = Update("Studio", 9)
        client = ForecastClient({recent: 400})
        alerts = CashAlerts(client)
        self.assertIsNone(alerts.receive(recent))
        self.assertIsNone(alerts.receive(Update("Studio", 8)))
        self.assertIsNone(alerts.receive(recent))
        self.assertEqual(client.calls, [recent])
