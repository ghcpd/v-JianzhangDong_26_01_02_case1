import os
import unittest
from app import loader


class LoaderTests(unittest.TestCase):
    def test_load_existing_file(self):
        path = os.path.join(os.path.dirname(__file__), "..", "data", "orders.json")
        data = loader.load_orders(path)
        self.assertIsInstance(data, list)
        self.assertGreaterEqual(len(data), 1)

    def test_missing_file_raises(self):
        with self.assertRaises(FileNotFoundError):
            loader.load_orders("this-file-does-not-exist.json")


if __name__ == "__main__":
    unittest.main()
