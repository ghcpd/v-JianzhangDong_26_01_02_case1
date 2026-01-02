import unittest
from app import analyzer


class AnalyzerTests(unittest.TestCase):
    def test_basic_aggregation(self):
        orders = [
            {"id": 1, "status": "paid", "amount": 10},
            {"id": 2, "status": "unpaid", "amount": 5},
            {"id": 3, "status": "paid", "amount": 30},
        ]
        res = analyzer.analyze_orders(orders)
        self.assertEqual(res["paid_order_count"], 2)
        self.assertEqual(res["total_paid_amount"], 40.0)
        self.assertAlmostEqual(res["average_paid_amount"], 20.0)

    def test_empty_list(self):
        res = analyzer.analyze_orders([])
        self.assertEqual(res["paid_order_count"], 0)
        self.assertEqual(res["total_paid_amount"], 0.0)
        self.assertEqual(res["average_paid_amount"], 0.0)


if __name__ == "__main__":
    unittest.main()
