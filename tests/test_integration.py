import os
import io
import sys
import unittest
from app import main


class IntegrationTests(unittest.TestCase):
    def test_run_success(self):
        data_path = os.path.join(os.path.dirname(__file__), "..", "data", "orders.json")
        # capture stdout
        old_stdout = sys.stdout
        sys.stdout = io.StringIO()
        try:
            rc = main.run(data_path)
            out = sys.stdout.getvalue()
        finally:
            sys.stdout = old_stdout

        self.assertEqual(rc, 0)
        self.assertIn("Paid Orders:", out)


if __name__ == "__main__":
    unittest.main()
