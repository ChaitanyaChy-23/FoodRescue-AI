import unittest

from environment.supplier import Supplier


class TestSupplier(unittest.TestCase):

    def setUp(self):
        self.supplier = Supplier("S1", "Supermarket A", "supermarket")

    def test_set_supply(self):
        self.supplier.set_supply("bakery", 20)
        self.assertEqual(self.supplier.get_supply("bakery"), 20)

    def test_missing_supply(self):
        self.assertEqual(self.supplier.get_supply("fruits_vegetables"), 0)

    def test_negative_supply(self):
        with self.assertRaises(ValueError):
            self.supplier.set_supply("bakery", -10)


if __name__ == "__main__":
    unittest.main()