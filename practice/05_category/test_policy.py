from __future__ import annotations

import unittest

from client import CategoryClient, Prediction, Suggestion
from policy import suggest_accounts


class CategoryTests(unittest.TestCase):
    def test_the_most_likely_label_is_not_the_most_likely_account(self):
        scores = (
            Prediction("hotel", 4500),
            Prediction("rail", 3000),
            Prediction("taxi", 2500),
        )
        client = CategoryClient({"trip": scores})
        mapping = {"hotel": "Lodging", "rail": "Transit", "taxi": "Transit"}

        actual = suggest_accounts("trip", mapping, client)

        self.assertEqual(
            actual, [Suggestion("Transit", 5500), Suggestion("Lodging", 4500)]
        )
        self.assertEqual(client.calls, ["trip"])

    def test_unmapped_probability_stays_unassigned(self):
        client = CategoryClient(
            {"lunch": (Prediction("meal", 7000), Prediction("other", 3000))}
        )
        actual = suggest_accounts("lunch", {"meal": "Meals"}, client)
        self.assertEqual(actual, [Suggestion("Meals", 7000)])

    def test_empty_catalog_needs_no_prediction(self):
        client = CategoryClient({})
        self.assertEqual(suggest_accounts("taxi", {}, client), [])
        self.assertEqual(client.calls, [])
