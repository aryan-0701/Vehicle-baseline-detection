import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pandas as pd

from src.requirement_extraction import load_requirements
from src.requirement_normalization import normalize_requirements
from src.requirement_matching import match_requirements
from src.baseline_derivation import derive_baseline


# Load requirement document
vehicle_name, reqs = load_requirements("data/new_vehicle_requirements.json")

# Normalize requirements
structured_requirements = normalize_requirements(reqs)

# Load historical vehicle database
vehicle_specs = pd.read_csv("data/historical_vehicle_specs.csv")

print("Vehicles in database:", vehicle_specs.shape[0])

# Run requirement matching
match_results = match_requirements(vehicle_specs, structured_requirements)

# Derive baseline vehicle
baseline, top_candidates = derive_baseline(match_results)

print("\nNew Vehicle Program:", vehicle_name)

print("\nRecommended Baseline Model")
print("--------------------------------")

print(
    baseline["make"],
    baseline["model"],
    int(baseline["year"]),
    "Score:",
    round(baseline["match_score"], 2)
)

print("\nTop Candidate Vehicles")
print("--------------------------------")

print(top_candidates)