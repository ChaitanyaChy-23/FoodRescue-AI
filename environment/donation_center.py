class DonationCenter:

    def __init__(self, center_id, name):
        self.center_id = center_id
        self.name = name
        self.daily_demand = {}
        self.received_food = {}

    # Set food demand
    def set_demand(self, food_category, quantity_kg):

        if quantity_kg < 0:
            raise ValueError("Demand cannot be negative")

        self.daily_demand[food_category] = quantity_kg

    # Get remaining demand
    def get_remaining_demand(self, food_category):

        demand = self.daily_demand.get(food_category, 0)
        received = self.received_food.get(food_category, 0)

        return max(0, demand - received)

    # Receive food
    def receive_food(self, food_category, quantity_kg):

        if quantity_kg <= 0:
            raise ValueError("Received quantity must be positive")

        self.received_food[food_category] = (
            self.received_food.get(food_category, 0) + quantity_kg
        )
    # Reset received food at the beginning of a new day
    def reset_daily_received(self):
        self.received_food = {}
    # Display center details
    def get_details(self):

        return {
            "center_id": self.center_id,
            "name": self.name,
            "daily_demand": self.daily_demand,
            "received_food": self.received_food
        }