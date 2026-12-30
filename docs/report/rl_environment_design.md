
# FoodRescue AI - RL Environment Design

## 1. Objective
Develop a custom Gymnasium environment where a
Reinforcement Learning agent learns to redistribute
surplus food from suppliers to donation centers.

## 2. Environment
- Suppliers: 5
- Donation Centers: 4
- Vehicles: 3
- Vehicle Capacity: 50 kg
- Food Categories: 3
- Episode Duration: 7 days

## 3. State Space
The agent observes:
- Available inventory at each supplier.
- Food quantity approaching expiry.
- Remaining demand at each donation center.
- Current simulation day.

## 4. Action Space
Discrete action space containing 60 actions.

Each action represents a combination of:
- Supplier (5 choices)
- Donation Center (4 choices)
- Food Category (3 choices)

The environment determines the feasible delivery
quantity while enforcing inventory, demand, and
vehicle capacity constraints.

## 5. Reward Design
Initial reward components:
- Positive reward for successful redistribution.
- Negative reward for food expiry.
- Negative reward for invalid actions.
- Reward for satisfying food demand through delivery.

Reward coefficients will be tuned experimentally.

## 6. Episode
One episode represents seven simulation days.

## 7. Evaluation
Compare the RL agent against the rule-based baseline
using:
- Food redistributed.
- Food expired.
- Demand satisfaction.
- Successful deliveries.
- Total episode reward.

## 8. Detailed State Representation

The agent observes the following information:

- Available food inventory at each supplier.
- Remaining shelf life of available food batches.
- Remaining demand at each donation center.
- Current simulation day.

Inventory information is represented using food category
and remaining shelf-life information.

## 9. Action Execution and Day Progression

The action space contains 61 discrete actions.

- Actions 0-59: Select a supplier, donation center,
  and food category.
- Action 60: End the current day and advance the
  simulation to the next day.

For delivery actions, the environment determines the
feasible quantity based on:

- Available supplier inventory.
- Remaining donation center demand.
- Vehicle capacity.

Invalid actions are handled by the environment.

## 10. Initial Reward Structure

The reward function initially includes:

- Positive reward for successful food redistribution.
- Negative reward for food expiry.
- Negative reward for invalid delivery actions.
- Additional positive reward for satisfying demand.

Reward coefficients will be tuned through experiments
to balance food redistribution, waste reduction,
and demand satisfaction.

## 11. Observation and Action Dimensions

### Observation Space

The initial observation contains 43 numerical values:

- 15 supplier inventory values.
- 15 remaining shelf-life values.
- 12 donation center demand values.
- 1 current simulation day value.

Inventory quantities, demand quantities, and day
information will be normalized for stable RL training.

### Action Mapping

Actions 0-59 represent supplier, donation center,
and food category combinations.

Action index formula:

action = (supplier_index * 4 + center_index) * 3
         + category_index

Action 60 represents ending the current simulation day.

### Delivery Execution

For a valid delivery action, the environment calculates:

delivery_quantity = minimum of:
- Available inventory.
- Remaining demand.
- Vehicle capacity.

The environment executes the delivery and returns
the updated observation and reward.
