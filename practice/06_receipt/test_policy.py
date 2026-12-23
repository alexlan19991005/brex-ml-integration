import unittest

from client import Field, Receipt, ModelUnavailable, ReplayClient
from policy import decide


class PolicyTests(unittest.TestCase):
    def test_partial(self):
        x = Receipt("a", ("currency",))
        client = ReplayClient({x: (Field("merchant", " Cafe ", .8), Field("total", "7.50", .98))})
        actual = decide(x, client)
        self.assertEqual(actual, {"merchant": "Cafe", "total": "7.50"})
        self.assertEqual(client.calls, [x])

    def test_locked(self):
        x = Receipt("b", ("currency", "merchant", "total"))
        client = ReplayClient({})
        actual = decide(x, client)
        self.assertEqual(actual, {})
        self.assertEqual(client.calls, [])


if __name__ == "__main__":
    unittest.main()
