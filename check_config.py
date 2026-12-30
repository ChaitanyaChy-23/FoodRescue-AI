
import json

with open("config/simulation_config.json", "r") as file:
    config = json.load(file)

print("Project:", config["project_name"])
print("Suppliers:", len(config["suppliers"]))
print("Donation Centers:", len(config["donation_centers"]))
print("Vehicles:", len(config["vehicles"]))
print("Food Categories:", len(config["food_categories"]))

print("\nConfiguration loaded successfully!")
