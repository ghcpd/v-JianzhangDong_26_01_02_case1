import unittest
from app import formatter


class FormatterTests(unittest.TestCase):
    def test_formatting(self):
        res = {"paid_order_count": 2, "total_paid_amount": 123.456, "average_paid_amount": 61.728}
        out = formatter.format_report(res)
        self.assertIn("Paid Orders: 2", out)
        self.assertIn("Total Amount: 123.46", out)
        self.assertIn("Average Amount: 61.73", out)


if __name__ == "__main__":
    unittest.main()
