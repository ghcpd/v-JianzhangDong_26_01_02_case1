import os
import unittest
from app import loader, analyzer, formatter, utils, main


class TestApp(unittest.TestCase):

    def test_load_orders_success(self):
        data = loader.load_orders("data/orders.json")
        self.assertIsInstance(data, list)
        self.assertEqual(len(data), 3)
        self.assertEqual(data[0]["id"], 1)

    def test_load_orders_missing(self):
        with self.assertRaises(FileNotFoundError):
            loader.load_orders("data/does_not_exist.json")

    def test_safe_divide(self):
        self.assertEqual(utils.safe_divide(10, 2), 5)
        self.assertEqual(utils.safe_divide(1, 0), 0.0)
        self.assertEqual(utils.safe_divide("a", 2), 0.0)

    def test_analyze_orders_basic(self):
        orders = [
            {"id": 1, "status": "paid", "amount": 120},
            {"id": 2, "status": "unpaid", "amount": 80},
            {"id": 3, "status": "paid", "amount": 200},
        ]
        res = analyzer.analyze_orders(orders)
        self.assertEqual(res["paid_order_count"], 2)
        self.assertAlmostEqual(res["total_paid_amount"], 320.0)
        self.assertAlmostEqual(res["average_paid_amount"], 160.0)

    def test_analyze_orders_skips_invalid(self):
        orders = [
            {"id": 1, "status": "paid", "amount": 50},
            "not-a-dict",
            {"id": 2, "status": "paid", "amount": "invalid"},
        ]
        res = analyzer.analyze_orders(orders)
        self.assertEqual(res["paid_order_count"], 1)
        self.assertAlmostEqual(res["total_paid_amount"], 50.0)

    def test_format_report(self):
        r = {"paid_order_count": 2, "total_paid_amount": 320, "average_paid_amount": 160}
        s = formatter.format_report(r)
        self.assertIn("Paid Orders: 2", s)
        self.assertIn("Total Amount: 320.00", s)
        self.assertIn("Average Amount: 160.00", s)

    def test_main_run_returns_report(self):
        out = main.run("data/orders.json")
        self.assertIsInstance(out, str)
        self.assertIn("Paid Orders:", out)


if __name__ == "__main__":
    unittest.main()
