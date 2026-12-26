from __future__ import annotations

from client import Attempt, VelocityClient


def flag_attempts(
    attempts: list[Attempt],
    client: VelocityClient,
    *,
    unordered: bool = False,
) -> list[bool]:
    raise NotImplementedError
