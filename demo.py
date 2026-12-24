from client import Expense, ModelUnavailable, ReplayClient
from policy import decide


def main():
    client = ReplayClient()
    expenses = [
        Expense("lunch", 1000),
        Expense("hotel", 20000),
        Expense("cost_tie", 10000),
        Expense("slow", 900),
        Expense("invalid_score", 700),
        Expense("missing", 800),
    ]
    for expense in expenses:
        try:
            result = decide(expense, client)
        except NotImplementedError:
            try:
                result = f"raw score {client.predict(expense)}"
            except (TimeoutError, ModelUnavailable) as exc:
                result = type(exc).__name__
        print(expense, result)


if __name__ == "__main__":
    main()
