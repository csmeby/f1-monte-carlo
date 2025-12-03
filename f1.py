"""
F1 Drivers' Championship Monte Carlo Simulator
---------------------------------------------

This script simulates the outcome of the current Formula 1 Drivers' Championship
using driver ratings as probabilistic weighting factors.

The simulation:
- Fetches real-world championship standings from https://f1api.dev
- Uses driver performance "strength ratings" as probability weights
- Randomly samples race results using weighted selection without replacement
- Applies official FIA points scoring for Grands Prix and Sprints
- Runs a configurable number of Monte Carlo simulations
- Outputs the probability of each driver winning the championship

Author: Connor Smeby
GitHub: https://github.com/csmeby
"""

import requests
import random
from collections import Counter

URL = "https://f1api.dev/api/current/drivers-championship"
GP_POINTS = [25, 18, 15, 12, 10, 8, 6, 4, 2, 1, 0]
SPRINT_POINTS = [8, 7, 6, 5, 4, 3, 2, 1, 0]

### Driver strength values based on F1 2025 game ratings ###
DRIVER_STRENGTH = {
    "Norris": .92,
    "Verstappen": 0.95,
    "Piastri": 0.91,
    "Russell": 0.92,
    "Leclerc": 0.92,
    "Hamilton": 0.91,
    "Kimi Antonelli": 0.80,
    "Albon": 0.85,
    "Sainz": 0.85,
    "Hadjar": 0.82,
    "Hulkenberg": 0.86,
    "Alonso": 0.89,
    "Bearman": 0.80,
    "Lawson": 0.77,
    "Tsunoda": 0.77,
    "Ocon": 0.83,
    "Stroll": 0.77,
    "Gasly": 0.85,
    "Bortoleto": 0.79,
    "Colapinto": 0.73,
    "Doohan": 0.0, ### Doohan was replaced mid season by Colapinto, however he is still in the championship stats so he must be included ###
}

def get_points():
    """
    Fetch current championship points from the F1 API.

    Returns:
        dict: Mapping of driver surname -> points
    """
    resp = requests.get(URL, timeout=10)
    resp.raise_for_status()
    data = resp.json()
    points = {}
    for entry in data["drivers_championship"]:
        surname = entry["driver"]["surname"]
        point = entry["points"]
        points[surname] = point
    return points

def sample_race_order(drivers, strengths):
    """
    Sample a full race finishing order using weighted random selection.

    Uses weighted selection WITHOUT replacement.

    Args:
        drivers: List of driver surnames
        strengths: Dict of driver -> strength

    Returns:
        List representing race finishing order
    """
    remaining = drivers[:]
    order = []
    while remaining:
        total_strength = sum(strengths[d] for d in remaining)
        r = random.random() * total_strength
        cumulative = 0.0
        for d in remaining:
            cumulative += strengths[d]
            if cumulative >= r:
                order.append(d)
                remaining.remove(d)
                break
    return order

def apply_race_result(current_points, race_order, points_table):
    """
    Apply race or sprint results to the standings.

    Args:
        current_points: dict of driver -> points
        race_order: finishing order
        points_table: scoring system

    Returns:
        Updated points dict
    """
    new_points = current_points.copy()
    for pos, driver in enumerate(race_order):
        if pos < len(points_table):
            new_points[driver] = new_points.get(driver, 0) + points_table[pos]
        else:
            break
    return new_points

def simulate_season(drivers, starting_points, strengths, n_races, n_sprints, gp_points=GP_POINTS, sprint_points=SPRINT_POINTS):
    """
    Simulate the remainder of the season.

    Args:
        drivers: list of driver surnames
        starting_points: initial points table
        strengths: driver -> strength dict
        n_races: number of Grands Prix remaining
        n_sprints: number of Sprint races remaining
        gp_points: points system for main races
        sprint_points: points system for sprint races

    Returns:
        Final championship points
    """
    points = starting_points.copy()

    for _ in range(n_races):
        order = sample_race_order(drivers, strengths)
        points = apply_race_result(points, order, gp_points)

        if n_sprints > 0 and sprint_points is not None:
            sprint_order = sample_race_order(drivers, strengths)
            points = apply_race_result(points, sprint_order, sprint_points)
            n_sprints -= 1

    return points

def monte_carlo_championship(drivers, starting_points, strengths, n_races, n_sprints, n_sims=10000):
    """
    Run a Monte Carlo simulation of the championship.

    Args:
        drivers: list of driver surnames
        starting_points: dict of starting points
        strengths: dict of strength ratings
        n_races: races left
        n_sprints: sprints left
        n_sims: number of Monte Carlo iterations

    Returns:
        Tuple:
            - dict of driver -> probability of winning championship
            - Counter of driver -> number of simulated championship wins
    """
    winner_counts = Counter()

    for _ in range(n_sims):
        final_points = simulate_season(drivers, starting_points, strengths, n_races=n_races, n_sprints=n_sprints, gp_points=GP_POINTS, sprint_points=SPRINT_POINTS)

        max_pts = max(final_points.values())
        winners = [d for d, p in final_points.items() if p == max_pts]
        for w in winners:
            winner_counts[w] += 1

    total_sims = n_sims
    probs = {d: winner_counts[d] / total_sims for d in drivers}
    return probs, winner_counts

if __name__ == "__main__":
    points = get_points()
    drivers = list(points.keys())

    n_races_left = 1      ### modify to current num of races left
    n_sprints_left = 0    ### modify to current num of sprints left
    n_sims = 10000        ### amount of sims to run

    probs, winner_counts = monte_carlo_championship(drivers, points, DRIVER_STRENGTH, n_races_left, n_sprints_left, n_sims)

    print(f"Over {n_sims} simulations, here are the odds of each driver winning the championship:\n")
    for d in sorted(drivers, key=lambda x: -probs[x]):
        win_count = winner_counts[d]
        p = probs[d]
        print(f"{d}: {p:.2%} ({win_count} wins)")