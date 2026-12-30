
class Vehicle:

    def __init__(self, vehicle_id, capacity_kg):

        self.vehicle_id = vehicle_id
        self.capacity_kg = capacity_kg
        self.current_load = 0

    def remaining_capacity(self):

        return self.capacity_kg - self.current_load

    def load_food(self, quantity_kg):

        if quantity_kg <= 0:
            raise ValueError("Loading quantity must be positive")

        if quantity_kg > self.remaining_capacity():
            raise ValueError("Vehicle capacity exceeded")

        self.current_load += quantity_kg

    def unload_food(self):

        unloaded = self.current_load
        self.current_load = 0

        return unloaded

    def get_details(self):

        return {
            "vehicle_id": self.vehicle_id,
            "capacity_kg": self.capacity_kg,
            "current_load": self.current_load,
            "remaining_capacity": self.remaining_capacity()
        }
