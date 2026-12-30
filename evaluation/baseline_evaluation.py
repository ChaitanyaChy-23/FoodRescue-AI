
from simulation.food_rescue_simulation import FoodRescueSimulation


def run_baseline_evaluation():

    print("\n" + "=" * 55)
    print("FOODRESCUE AI - BASELINE EVALUATION")
    print("=" * 55)

    # Create a fresh simulation
    simulation = FoodRescueSimulation()

    # Run the complete simulation
    total_days = simulation.config["simulation"]["duration_days"]

    for day in range(1, total_days + 1):
        simulation.current_day = day
        simulation.run_daily_simulation()

    # Generate performance report
    report = simulation.metrics.get_report()

    print("\n" + "=" * 55)
    print("BASELINE PERFORMANCE SUMMARY")
    print("=" * 55)

    for metric, value in report.items():
        print(f"{metric}: {value}")

    return report


if __name__ == "__main__":
    run_baseline_evaluation()

