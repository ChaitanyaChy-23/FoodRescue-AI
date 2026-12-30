import unittest

from environment.donation_center import DonationCenter


class TestDonationCenter(unittest.TestCase):

    def setUp(self):
        self.center = DonationCenter("D1", "Community Food Center")

    def test_set_demand(self):
        self.center.set_demand("bakery", 30)
        self.assertEqual(
            self.center.get_remaining_demand("bakery"), 30
        )

    def test_receive_food(self):
        self.center.set_demand("bakery", 30)
        self.center.receive_food("bakery", 10)

        self.assertEqual(
            self.center.get_remaining_demand("bakery"), 20
        )

    def test_demand_fully_satisfied(self):
        self.center.set_demand("bakery", 20)
        self.center.receive_food("bakery", 25)

        self.assertEqual(
            self.center.get_remaining_demand("bakery"), 0
        )

    def test_negative_demand(self):
        with self.assertRaises(ValueError):
            self.center.set_demand("bakery", -10)

    def test_invalid_received_quantity(self):
        with self.assertRaises(ValueError):
            self.center.receive_food("bakery", 0)
    def test_reset_daily_received(self):
        center = DonationCenter("D1", "Food Center")

        center.receive_food("bakery", 10)
        center.reset_daily_received()

        self.assertEqual(center.received_food, {})
        self.assertEqual(center.get_remaining_demand("bakery"), 0)

if __name__ == "__main__":
    unittest.main()