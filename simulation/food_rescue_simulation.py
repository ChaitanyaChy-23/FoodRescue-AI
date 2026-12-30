
import sys
import json
import pandas as pd
from pathlib import Path

# Add project root to Python search path
ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR))
from environment.vehicle import Vehicle
from environment.inventory import Inventory
from environment.supplier import Supplier
from environment.donation_center import DonationCenter
from environment.redistribution import Redistribution

class FoodRescueSimulation:

    def __init__(self):

        self.root = ROOT_DIR

        # Load configuration
        with open(self.root / "config" / "simulation_config.json") as file:
            self.config = json.load(file)

        # Load datasets
        self.supply_data = pd.read_csv(
            self.root / "data" / "sample" / "daily_supply.csv"
        )

        self.demand_data = pd.read_csv(
            self.root / "data" / "sample" / "daily_demand.csv"
        )

        # Initialize inventory
        self.inventory = Inventory()

        # Initialize suppliers
        self.suppliers = {}

        for item in self.config["suppliers"]:
            self.suppliers[item["id"]] = Supplier(
                item["id"],
                item["name"],
                item["type"]
            )

        # Initialize donation centers
        self.centers = {}

        for item in self.config["donation_centers"]:
            self.centers[item["id"]] = DonationCenter(
                item["id"],
                item["name"]
            )

        self.current_day = 1
        # Initialize vehicles
        self.vehicles = {}

        for item in self.config["vehicles"]:
            self.vehicles[item["id"]] = Vehicle(
                item["id"],
                item["capacity_kg"]
            )

        # Initialize redistribution engine
        self.redistribution = Redistribution(
            self.inventory,
            self.vehicles,
            self.centers
        )
        print("FoodRescue AI Simulation Initialized!")
        print("Suppliers:", len(self.suppliers))
        print("Donation Centers:", len(self.centers))
        print("Simulation Days:", self.config["simulation"]["duration_days"])
        print("Vehicles:", len(self.vehicles))
        print("\nVEHICLE DETAILS:")

        for vehicle_id, vehicle in self.vehicles.items():
            print(vehicle.get_details())

        total_capacity = sum(
            vehicle.capacity_kg
            for vehicle in self.vehicles.values()
        )

        print("Total Transport Capacity:", total_capacity, "kg")
        print("Redistribution Engine: Initialized")
    def load_daily_data(self):

        day_supply = self.supply_data[
            self.supply_data["day"] == self.current_day
        ]

        day_demand = self.demand_data[
            self.demand_data["day"] == self.current_day
        ]

        # Load supplier supply into inventory
        for _, row in day_supply.iterrows():

            supplier_id = row["supplier_id"]
            category = row["food_category"]
            quantity = row["quantity_kg"]

            self.suppliers[supplier_id].set_supply(category, quantity)

            shelf_life = self.config["food_categories"][category]["shelf_life_days"]

            batch_id = f"{supplier_id}_{category}_day{self.current_day}"

            self.inventory.add_batch(
                batch_id,
                supplier_id,
                category,
                quantity,
                self.current_day,
                shelf_life
            )

        # Load donation center demand
        for _, row in day_demand.iterrows():

            center_id = row["center_id"]
            category = row["food_category"]
            quantity = row["demand_kg"]

            self.centers[center_id].set_demand(category, quantity)

        print(f"\nDay {self.current_day} data loaded!")
        print("Supply records:", len(day_supply))
        print("Demand records:", len(day_demand))
        print("\nSUPPLIER SUPPLY:")

        for supplier_id, supplier in self.suppliers.items():
            print(supplier_id, supplier.daily_supply)

        print("\nDONATION CENTER DEMAND:")

        for center_id, center in self.centers.items():
            print(center_id, center.daily_demand)

        print("\nTOTAL INVENTORY:",
              sum(batch["quantity_kg"] for batch in self.inventory.get_inventory(self.current_day)),
              "kg")

if __name__ == "__main__":
    simulation = FoodRescueSimulation()
    simulation.load_daily_data()

    print("\nFIRST FOOD DELIVERY:")

    result = simulation.redistribution.deliver_food(
        vehicle_id="V1",
        supplier_id="S1",
        center_id="D1",
        food_category="fruits_vegetables",
        quantity_kg=20,
        current_day=1
    )

    print("Delivery Record:", result)

    print("Remaining S1 Inventory:",
          simulation.inventory.available_quantity(
              "S1", "fruits_vegetables", 1
          ), "kg")

    print("D1 Received Food:",
          simulation.centers["D1"].received_food)

    print("V1 Remaining Capacity:",
          simulation.vehicles["V1"].remaining_capacity(), "kg")