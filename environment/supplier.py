class Supplier:

    def __init__(self, supplier_id, name, supplier_type):
        self.supplier_id = supplier_id
        self.name = name
        self.supplier_type = supplier_type
        self.daily_supply = {}

    # Set daily food supply
    def set_supply(self, food_category, quantity_kg):

        if quantity_kg < 0:
            raise ValueError("Supply cannot be negative")

        self.daily_supply[food_category] = quantity_kg

    # Get available food
    def get_supply(self, food_category):

        return self.daily_supply.get(food_category, 0)

    # Display supplier details
    def get_details(self):

        return {
            "supplier_id": self.supplier_id,
            "name": self.name,
            "type": self.supplier_type,
            "daily_supply": self.daily_supply
        }