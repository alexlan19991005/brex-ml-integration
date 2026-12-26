from __future__ import annotations

from client import Alert, ForecastClient, Update


class CashAlerts:
    def __init__(self, client: ForecastClient):
        self.client = client

    def receive(self, update: Update) -> Alert | None:
        raise NotImplementedError
