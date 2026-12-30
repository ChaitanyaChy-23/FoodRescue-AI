
import json
from pathlib import Path

import numpy as np
import pandas as pd


# Find the main project directory
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Load simulation configuration
config_path = PROJECT_DIR / "config" / "simulation_config.json"

with open(config_path, "r") as file:
    config = json.load(file)


# Reproducible random generator
rng = np.random.default_rng(config["simulation"]["random_seed"])

days = config["simulation"]["duration_days"]

categories = config["food_categories"]
suppliers = config["suppliers"]
centers = config["donation_centers"]


# Average daily supply by supplier type and food category
supply_means = {
    "supermarket": {
        "fruits_vegetables": 35,
        "bakery": 18,
        "prepared_meals": 8
    },
    "restaurant": {
        "fruits_vegetables": 5,
        "bakery": 12,
        "prepared_meals": 30
    }
}


# Average daily demand by donation center
demand_means = {
    "D1": {
        "fruits_vegetables": 30,
        "bakery": 15,
        "prepared_meals": 20
    },
    "D2": {
        "fruits_vegetables": 20,
        "bakery": 25,
        "prepared_meals": 15
    },
    "D3": {
        "fruits_vegetables": 25,
        "bakery": 10,
        "prepared_meals": 30
    },
    "D4": {
        "fruits_vegetables": 35,
        "bakery": 20,
        "prepared_meals": 10
    }
}


# Generate daily food supply
supply_records = []

for day in range(1, days + 1):
    for supplier in suppliers:
        for category, details in categories.items():

            average = supply_means[supplier["type"]][category]

            quantity = max(
                0,
                round(rng.normal(average, average * 0.20))
            )

            supply_records.append({
                "day": day,
                "supplier_id": supplier["id"],
                "supplier_name": supplier["name"],
                "food_category": category,
                "quantity_kg": quantity,
                "shelf_life_days": details["shelf_life_days"]
            })


# Generate daily donation demand
demand_records = []

for day in range(1, days + 1):
    for center in centers:
        for category in categories:

            average = demand_means[center["id"]][category]

            quantity = max(
                0,
                round(rng.normal(average, average * 0.15))
            )

            demand_records.append({
                "day": day,
                "center_id": center["id"],
                "center_name": center["name"],
                "food_category": category,
                "demand_kg": quantity
            })


# Convert records into DataFrames
supply_df = pd.DataFrame(supply_records)
demand_df = pd.DataFrame(demand_records)


# Save generated datasets
output_dir = PROJECT_DIR / "data" / "sample"
output_dir.mkdir(parents=True, exist_ok=True)

supply_df.to_csv(output_dir / "daily_supply.csv", index=False)
demand_df.to_csv(output_dir / "daily_demand.csv", index=False)


# Display results
print("FoodRescue AI - Dataset Generation")
print("-----------------------------------")

print("Supply records:", len(supply_df))
print("Demand records:", len(demand_df))

print("\nTotal food supplied:", supply_df["quantity_kg"].sum(), "kg")
print("Total food demand:", demand_df["demand_kg"].sum(), "kg")

print("\nSupply dataset preview:")
print(supply_df.head())

print("\nDemand dataset preview:")
print(demand_df.head())

print("\nDatasets generated successfully!")
