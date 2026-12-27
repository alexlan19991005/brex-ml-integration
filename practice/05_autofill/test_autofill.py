from __future__ import annotations

import unittest

from autofill import Recommendation, recommend
from client import CategoryClient, Prediction


class AutofillTests(unittest.TestCase):
    def test_two_labels_can_describe_the_same_account(self):
        predictions = (
            Prediction("restaurant", 4500),
            Prediction("coffee", 3000),
            Prediction("grocery", 1500),
            Prediction("travel", 1000),
        )
        mapping = {
            "restaurant": "Meals",
            "coffee": "Meals",
            "grocery": "Office Supplies",
            "travel": "Travel",
        }
        client = CategoryClient({"lunch": predictions})

        result = recommend("lunch", mapping, client)

        self.assertEqual(result, Recommendation("fill", ("Meals",)))
        self.assertEqual(client.calls, ["lunch"])

    def test_a_close_runner_up_requires_the_employee_to_choose(self):
        predictions = (Prediction("inn", 6500), Prediction("taxi", 3500))
        mapping = {"inn": "Hotel", "taxi": "Transport"}
        client = CategoryClient({"trip": predictions})

        result = recommend("trip", mapping, client)

        self.assertEqual(result, Recommendation("suggest", ("Hotel", "Transport")))

    def test_an_unmapped_label_does_not_inflate_the_known_probability(self):
        predictions = (Prediction("coffee", 3800), Prediction("other", 6200))
        client = CategoryClient({"snack": predictions})
        result = recommend("snack", {"coffee": "Meals"}, client)
        self.assertEqual(result, Recommendation("blank", ()))
