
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
from evaluation.metrics import PerformanceMetrics

class FoodRescueSimulation:

    def __init__(self):

        self.root = ROOT_DIR
        self.metrics = PerformanceMetrics()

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

    def run_daily_simulation(self):

        print(f"\n{'='*50}")
        print(f"DAY {self.current_day} SIMULATION")
        print(f"{'='*50}")

        # Reset daily received food
        for center in self.centers.values():
            center.reset_daily_received()

        # Remove batches that expired before today
        expired = self.inventory.expire_batches(self.current_day)

        expired_quantity = sum(
            batch["quantity_kg"] for batch in expired
        )

        self.metrics.record_expired(expired_quantity)

        print("Expired Food Batches:", len(expired))
        print("Expired Food Quantity:", round(expired_quantity, 2), "kg")

        # Load today's supply and demand
        self.load_daily_data()

        # Perform food redistribution
        self.redistribute_food()

    def redistribute_food(self):

        total_delivered = 0
        vehicle_ids = list(self.vehicles.keys())
        vehicle_index = 0

        # Prioritize food with shorter shelf life
        categories = sorted(
            self.config["food_categories"],
            key=lambda category:
                self.config["food_categories"][category]["shelf_life_days"]
        )

        for category in categories:

            for center_id, center in self.centers.items():

                for supplier_id in self.suppliers:

                    while True:

                        remaining_demand = center.get_remaining_demand(category)

                        available = self.inventory.available_quantity(
                            supplier_id, category, self.current_day
                        )

                        if remaining_demand <= 0 or available <= 0:
                            break

                        vehicle_id = vehicle_ids[
                            vehicle_index % len(vehicle_ids)
                        ]

                        capacity = self.vehicles[
                            vehicle_id
                        ].remaining_capacity()

                        quantity = min(
                            remaining_demand,
                            available,
                            capacity
                        )

                        if quantity <= 0:
                            break

                        self.redistribution.deliver_food(
                            vehicle_id,
                            supplier_id,
                            center_id,
                            category,
                            quantity,
                            self.current_day
                        )
                        self.metrics.record_delivery(quantity)
                        total_delivered += quantity
                        vehicle_index += 1

        print("\nDAILY REDISTRIBUTION RESULTS")
        print("Total Food Delivered:", round(total_delivered, 2), "kg")

        return total_delivered

    def load_daily_data(self):

        day_supply = self.supply_data[
            self.supply_data["day"] == self.current_day
        ]

        day_demand = self.demand_data[
            self.demand_data["day"] == self.current_day
        ]
        self.metrics.record_supply(day_supply["quantity_kg"].sum())
        self.metrics.record_demand(day_demand["demand_kg"].sum())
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

    total_days = simulation.config["simulation"]["duration_days"]

    for day in range(1, total_days + 1):

        simulation.current_day = day

        simulation.run_daily_simulation()

    print("\n" + "="*50)
    print("SEVEN-DAY SIMULATION COMPLETED")
    print("="*50)

    print("\n" + "="*50)
    print("FINAL PERFORMANCE REPORT")
    print("="*50)

    report = simulation.metrics.get_report()

    for metric, value in report.items():
        print(f"{metric}: {value}")