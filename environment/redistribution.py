
class Redistribution:

    def __init__(self, inventory, vehicles, centers):
        self.inventory = inventory
        self.vehicles = vehicles
        self.centers = centers
        self.delivery_records = []

    def deliver_food(self, vehicle_id, supplier_id, center_id,
                     food_category, quantity_kg, current_day):

        vehicle = self.vehicles[vehicle_id]
        center = self.centers[center_id]

        if quantity_kg <= 0:
            raise ValueError("Delivery quantity must be positive")

        if quantity_kg > vehicle.remaining_capacity():
            raise ValueError("Vehicle capacity exceeded")

        remaining_demand = center.get_remaining_demand(food_category)

        if quantity_kg > remaining_demand:
            raise ValueError("Delivery exceeds remaining demand")

        available = self.inventory.available_quantity(
            supplier_id, food_category, current_day
        )

        if quantity_kg > available:
            raise ValueError("Insufficient inventory")

        self.inventory.deliver(
            supplier_id, food_category, quantity_kg, current_day
        )

        vehicle.load_food(quantity_kg)
        delivered = vehicle.unload_food()

        center.receive_food(food_category, delivered)

        record = {
            "vehicle_id": vehicle_id,
            "supplier_id": supplier_id,
            "center_id": center_id,
            "food_category": food_category,
            "quantity_kg": delivered,
            "day": current_day
        }

        self.delivery_records.append(record)

        return record
