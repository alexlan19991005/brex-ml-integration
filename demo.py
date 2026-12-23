from client import Expense, ModelUnavailable, ReplayClient
from policy import decide


def main():
    client = ReplayClient()
    for key, cents in [("a", 1000), ("b", 20000), ("c", 10000),
                       ("slow", 900), ("bad", 700), ("missing", 800)]:
        item = Expense(key, cents)
        try:
            result = decide(item, client)
        except NotImplementedError:
            try:
                result = f"raw score {client.predict(item)}"
            except (TimeoutError, ModelUnavailable) as exc:
                result = type(exc).__name__
        print(item, result)


if __name__ == "__main__":
    main()
