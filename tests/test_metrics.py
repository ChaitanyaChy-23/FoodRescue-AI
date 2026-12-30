import unittest

from evaluation.metrics import PerformanceMetrics


class TestPerformanceMetrics(unittest.TestCase):

    def setUp(self):
        self.metrics = PerformanceMetrics()

    def test_record_supply(self):
        self.metrics.record_supply(100)
        self.assertEqual(self.metrics.total_supplied, 100)

    def test_record_delivery(self):
        self.metrics.record_delivery(40)
        self.assertEqual(self.metrics.total_delivered, 40)
        self.assertEqual(self.metrics.successful_deliveries, 1)

    def test_demand_satisfaction(self):
        self.metrics.record_delivery(80)
        self.metrics.record_demand(100)

        self.assertEqual(self.metrics.demand_satisfaction(), 80)

    def test_expiry_rate(self):
        self.metrics.record_supply(200)
        self.metrics.record_expired(20)

        self.assertEqual(self.metrics.expiry_rate(), 10)

    def test_remaining_food(self):
        self.metrics.record_supply(200)
        self.metrics.record_delivery(150)
        self.metrics.record_expired(20)

        self.assertEqual(self.metrics.remaining_food(), 30)

    def test_zero_demand(self):
        self.assertEqual(self.metrics.demand_satisfaction(), 0)

    def test_zero_supply(self):
        self.assertEqual(self.metrics.expiry_rate(), 0)


if __name__ == "__main__":
    unittest.main()