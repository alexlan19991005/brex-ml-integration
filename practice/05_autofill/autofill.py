from __future__ import annotations

from dataclasses import dataclass

from client import CategoryClient


@dataclass(frozen=True)
class Recommendation:
    action: str
    accounts: tuple[str, ...]


def recommend(
    expense_id: str,
    account_by_label: dict[str, str],
    client: CategoryClient,
    *,
    sensitive_accounts: frozenset[str] = frozenset(),
) -> Recommendation:
    """Choose what the employee sees in the expense form."""
    preds = client.predict(expense_id)
    try:
        ranked = sorted(preds.items(), key=lambda item: (-item[1], item[0]))
        acct, prob = ranked[0]
        second_prob = ranked[1][1] if len(ranked) > 1 else 0.0

    except (TimeoutError, ModelUnavailable):
        return Recommendation("blank", ())

    if prob >= 0.65 and prob - second_prob >= 0.4:
        if sensitive_lst and acct in sensitive_lst:
            action = "suggest"
        else:
            action = "fill"
        return Recommendation(action, (acct, mapping.get(acct, None)))
    elif prob >= 0.4:
        return Recommendation("suggest", (acct, mapping.get(acct, None)))
    else:
        return Recommendation("blank", ())
