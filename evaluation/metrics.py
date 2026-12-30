class PerformanceMetrics:

    def __init__(self):

        self.total_supplied = 0
        self.total_delivered = 0
        self.total_expired = 0
        self.total_demand = 0
        self.successful_deliveries = 0

    # Record supplied food
    def record_supply(self, quantity):
        if quantity < 0:
            raise ValueError("Supply cannot be negative")

        self.total_supplied += quantity

    # Record delivered food
    def record_delivery(self, quantity):
        if quantity <= 0:
            raise ValueError("Delivery must be positive")

        self.total_delivered += quantity
        self.successful_deliveries += 1

    # Record expired food
    def record_expired(self, quantity):
        if quantity < 0:
            raise ValueError("Expired quantity cannot be negative")

        self.total_expired += quantity

    # Record total demand
    def record_demand(self, quantity):
        if quantity < 0:
            raise ValueError("Demand cannot be negative")

        self.total_demand += quantity

    # Calculate demand satisfaction
    def demand_satisfaction(self):

        if self.total_demand == 0:
            return 0

        return (self.total_delivered / self.total_demand) * 100

    # Calculate expiry rate
    def expiry_rate(self):

        if self.total_supplied == 0:
            return 0

        return (self.total_expired / self.total_supplied) * 100

    # Calculate remaining food
    def remaining_food(self):

        return max(
            0,
            self.total_supplied - self.total_delivered - self.total_expired
        )

    # Display performance report
    def get_report(self):

        return {
            "total_supplied_kg": round(self.total_supplied, 2),
            "total_delivered_kg": round(self.total_delivered, 2),
            "total_expired_kg": round(self.total_expired, 2),
            "remaining_food_kg": round(self.remaining_food(), 2),
            "total_demand_kg": round(self.total_demand, 2),
            "demand_satisfaction_percent": round(
                self.demand_satisfaction(), 2
            ),
            "expiry_rate_percent": round(self.expiry_rate(), 2),
            "successful_deliveries": self.successful_deliveries
        }