from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Update:
    company: str
    version: int


@dataclass(frozen=True)
class Alert:
    company: str
    version: int
    kind: str


class ForecastClient:
    def __init__(self, forecasts: dict[Update, int | TimeoutError]):
        self.forecasts = forecasts
        self.calls: list[Update] = []

    def predict(self, update: Update) -> int:
        self.calls.append(update)
        forecast = self.forecasts[update]
        if isinstance(forecast, TimeoutError):
            raise forecast
        return forecast
