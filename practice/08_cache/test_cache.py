from __future__ import annotations

import unittest
from unittest.mock import Mock

from cache import AccountCache
from client import AccountClient, Query


class CacheTests(unittest.TestCase):
    def test_two_lookups_in_the_same_second_share_one_prediction(self):
        query = Query("Studio", "Corner Cafe", "v1")
        client = AccountClient({query: "Meals"})
        clock = Mock(return_value=100)
        cache = AccountCache(client, clock)

        self.assertEqual(cache.lookup(query), "Meals")
        self.assertEqual(cache.lookup(query), "Meals")
        self.assertEqual(client.calls, [query])
