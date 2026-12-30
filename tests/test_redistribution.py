
import unittest

from environment.inventory import Inventory
from environment.vehicle import Vehicle
from environment.donation_center import DonationCenter
from environment.redistribution import Redistribution


class TestRedistribution(unittest.TestCase):

    def setUp(self):

        self.inventory = Inventory()
        self.inventory.add_batch(
            "B1", "S1", "fruits_vegetables", 40, 1, 3
        )

        self.vehicles = {
            "V1": Vehicle("V1", 50)
        }

        self.centers = {
            "D1": DonationCenter("D1", "Food Center")
        }

        self.centers["D1"].set_demand("fruits_vegetables", 30)

        self.redistribution = Redistribution(
            self.inventory,
            self.vehicles,
            self.centers
        )

    def test_successful_delivery(self):

        record = self.redistribution.deliver_food(
            "V1", "S1", "D1", "fruits_vegetables", 20, 1
        )

        self.assertEqual(record["quantity_kg"], 20)
        self.assertEqual(
            self.inventory.available_quantity(
                "S1", "fruits_vegetables", 1
            ), 20
        )
        self.assertEqual(
            self.centers["D1"].received_food["fruits_vegetables"], 20
        )

    def test_vehicle_capacity_limit(self):

        with self.assertRaises(ValueError):
            self.redistribution.deliver_food(
                "V1", "S1", "D1", "fruits_vegetables", 60, 1
            )

    def test_demand_limit(self):

        with self.assertRaises(ValueError):
            self.redistribution.deliver_food(
                "V1", "S1", "D1", "fruits_vegetables", 35, 1
            )

    def test_insufficient_inventory(self):

        with self.assertRaises(ValueError):
            self.redistribution.deliver_food(
                "V1", "S1", "D1", "fruits_vegetables", 45, 1
            )

    def test_expired_food(self):

        with self.assertRaises(ValueError):
            self.redistribution.deliver_food(
                "V1", "S1", "D1", "fruits_vegetables", 10, 4
            )


if __name__ == "__main__":
    unittest.main()
