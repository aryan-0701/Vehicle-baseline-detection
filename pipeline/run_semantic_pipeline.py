import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pandas as pd

from src.requirement_extraction import load_requirements
from src.semantic_matching import build_vehicle_vector_db
from src.semantic_matching import search_similar_vehicles


# Load requirements
vehicle_name, requirements = load_requirements(
    "data/new_vehicle_requirements.json"
)

# Load vehicle specs
vehicle_specs = pd.read_csv("data/historical_vehicle_specs.csv")

print("Building vehicle vector database...")

db, embedder = build_vehicle_vector_db(vehicle_specs)

print("Vector database built")

# Search similar vehicles
results = search_similar_vehicles(requirements, db, embedder)

print("\nNew Vehicle Program:", vehicle_name)

print("\nTop Similar Vehicles (Semantic Matching)")
print("--------------------------------")

for r in results:
    print(r)