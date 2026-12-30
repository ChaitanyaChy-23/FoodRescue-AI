
import unittest

from environment.inventory import Inventory


class TestInventory(unittest.TestCase):

    def setUp(self):
        self.inventory = Inventory()

        self.inventory.add_batch(
            "B001", "S1", "bakery", 20, 1, 2
        )

        self.inventory.add_batch(
            "B002", "S1", "bakery", 30, 1, 4
        )

    def test_available_quantity(self):
        result = self.inventory.available_quantity(
            "S1", "bakery", 1
        )
        self.assertEqual(result, 50)

    def test_fefo_delivery(self):
        result = self.inventory.deliver(
            "S1", "bakery", 25, 1
        )

        self.assertEqual(result["delivered_kg"], 25)
        self.assertEqual(result["batches"][0]["batch_id"], "B001")
        self.assertEqual(result["batches"][0]["quantity_kg"], 20)

        remaining = self.inventory.available_quantity(
            "S1", "bakery", 1
        )
        self.assertEqual(remaining, 25)

    def test_expired_food_removed(self):
        expired = self.inventory.expire_batches(3)

        self.assertEqual(len(expired), 1)
        self.assertEqual(expired[0]["batch_id"], "B001")

    def test_insufficient_inventory(self):
        with self.assertRaises(ValueError):
            self.inventory.deliver(
                "S1", "bakery", 100, 1
            )


if __name__ == "__main__":
    unittest.main()
