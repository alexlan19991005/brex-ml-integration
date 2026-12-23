import unittest
from unittest.mock import Mock

from client import Action, Expense, ModelClient, ReplayClient
from policy import decide


class ClientTests(unittest.TestCase):
    def test_replay(self):
        self.assertEqual(ReplayClient().predict(Expense("a", 1000)), 0.03)


@unittest.skip("Remove this decorator when starting the policy")
class PolicyTests(unittest.TestCase):
    def setUp(self):
        self.client = Mock(spec=ModelClient)
        self.client.predict.return_value = 0.03

    def test_small_expense(self):
        item = Expense("small", 1000)
        result = decide(item, self.client)
        self.assertEqual(result.action, Action.APPROVE)
        self.assertTrue(result.reason.strip())
        self.client.predict.assert_called_once_with(item)

    def test_larger_expense(self):
        result = decide(Expense("large", 20000), self.client)
        self.assertEqual(result.action, Action.REVIEW)
        self.assertTrue(result.reason.strip())
