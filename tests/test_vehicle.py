
import unittest
from environment.vehicle import Vehicle


class TestVehicle(unittest.TestCase):

    def setUp(self):
        self.vehicle = Vehicle("V1", 50)

    def test_initial_capacity(self):
        self.assertEqual(self.vehicle.remaining_capacity(), 50)

    def test_load_food(self):
        self.vehicle.load_food(30)
        self.assertEqual(self.vehicle.current_load, 30)
        self.assertEqual(self.vehicle.remaining_capacity(), 20)

    def test_capacity_limit(self):
        self.vehicle.load_food(40)

        with self.assertRaises(ValueError):
            self.vehicle.load_food(20)

    def test_unload_food(self):
        self.vehicle.load_food(35)

        unloaded = self.vehicle.unload_food()

        self.assertEqual(unloaded, 35)
        self.assertEqual(self.vehicle.current_load, 0)

    def test_invalid_loading(self):
        with self.assertRaises(ValueError):
            self.vehicle.load_food(0)


if __name__ == "__main__":
    unittest.main()
