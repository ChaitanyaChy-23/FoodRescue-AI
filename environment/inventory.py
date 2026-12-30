
class Inventory:
    def __init__(self):
        self.batches = []

    # Add a new food batch
    def add_batch(self, batch_id, supplier_id, food_category,
                  quantity_kg, arrival_day, shelf_life_days):

        if quantity_kg <= 0 or shelf_life_days <= 0:
            raise ValueError("Quantity and shelf life must be positive")

        if any(batch["batch_id"] == batch_id for batch in self.batches):
            raise ValueError("Batch ID already exists")

        batch = {
            "batch_id": batch_id,
            "supplier_id": supplier_id,
            "food_category": food_category,
            "quantity_kg": float(quantity_kg),
            "arrival_day": arrival_day,
            "expiry_day": arrival_day + shelf_life_days
        }

        self.batches.append(batch)

    # Remove expired food batches
    def expire_batches(self, current_day):
        expired = []

        for batch in self.batches:
            if current_day >= batch["expiry_day"]:
                expired.append(batch)

        self.batches = [
            batch for batch in self.batches
            if current_day < batch["expiry_day"]
        ]

        return expired

    # Calculate available quantity
    def available_quantity(self, supplier_id, food_category, current_day):
        self.expire_batches(current_day)

        total = 0

        for batch in self.batches:
            if (batch["supplier_id"] == supplier_id and
                batch["food_category"] == food_category):
                total += batch["quantity_kg"]

        return total

    # Deliver food using earliest-expiry-first strategy
    def deliver(self, supplier_id, food_category, quantity_kg, current_day):
        if quantity_kg <= 0:
            raise ValueError("Delivery quantity must be positive")

        self.expire_batches(current_day)

        available = self.available_quantity(
            supplier_id, food_category, current_day
        )

        if quantity_kg > available:
            raise ValueError("Insufficient available inventory")

        remaining = float(quantity_kg)
        delivered_batches = []

        eligible_batches = sorted(
            [
                batch for batch in self.batches
                if batch["supplier_id"] == supplier_id
                and batch["food_category"] == food_category
            ],
            key=lambda batch: batch["expiry_day"]
        )

        for batch in eligible_batches:
            if remaining <= 0:
                break

            amount = min(batch["quantity_kg"], remaining)

            batch["quantity_kg"] -= amount
            remaining -= amount

            delivered_batches.append({
                "batch_id": batch["batch_id"],
                "quantity_kg": amount
            })

        # Remove completely consumed batches
        self.batches = [
            batch for batch in self.batches
            if batch["quantity_kg"] > 0
        ]

        return {
            "delivered_kg": quantity_kg,
            "batches": delivered_batches
        }

    # Display current inventory
    def get_inventory(self, current_day):
        self.expire_batches(current_day)

        inventory = []

        for batch in self.batches:
            inventory.append({
                **batch,
                "remaining_shelf_life_days":
                    batch["expiry_day"] - current_day
            })

        return inventory
