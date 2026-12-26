from __future__ import annotations

import unittest

from client import Cell, Reading, ReceiptClient
from policy import build_patch


class ReceiptTests(unittest.TestCase):
    def test_employee_cleared_merchant_while_photo_was_processing(self):
        original = {
            "merchant": Cell("", 0),
            "total": Cell("", 0),
            "currency": Cell("USD", 1),
        }
        current = {**original, "merchant": Cell("", 2)}
        reader = ReceiptClient(
            (Reading("merchant", "Cafe", 0.99), Reading("total", "7.50", 0.98))
        )

        patch = build_patch("lunch", original, current, reader)

        self.assertEqual(patch, {"total": "7.50"})
        self.assertEqual(current["total"], Cell("", 0))

    def test_invalid_reading_does_not_hide_valid_alternative(self):
        blank = {"merchant": Cell("", 1), "total": Cell("", 1), "currency": Cell("", 1)}
        reader = ReceiptClient(
            (
                Reading("total", "7,50", 1.0),
                Reading("total", " 7.50 ", 0.99),
                Reading("currency", "CAD", 0.96),
            )
        )
        patch = build_patch("train", blank, blank, reader)
        self.assertEqual(patch, {"total": "7.50", "currency": "CAD"})

    def test_completed_form_skips_model(self):
        form = {
            "merchant": Cell("Cafe", 1),
            "total": Cell("7.50", 1),
            "currency": Cell("USD", 1),
        }
        reader = ReceiptClient(())
        self.assertEqual(build_patch("lunch", form, form, reader), {})
        self.assertEqual(reader.calls, [])
