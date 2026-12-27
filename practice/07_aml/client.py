from __future__ import annotations


class AnomalyClient:
    """Higher scores mean more unusual transfers. The scale has no upper bound."""

    def __init__(self, replies: dict[str, float | TimeoutError]):
        self.replies = replies
        self.calls: list[str] = []

    def predict(self, transfer_id: str) -> float:
        self.calls.append(transfer_id)
        reply = self.replies[transfer_id]
        if isinstance(reply, TimeoutError):
            raise reply
        return reply
