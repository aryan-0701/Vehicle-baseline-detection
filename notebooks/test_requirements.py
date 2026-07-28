import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.requirement_extraction import load_requirements
from src.requirement_normalization import normalize_requirements

vehicle, reqs = load_requirements("data/new_vehicle_requirements.json")

structured = normalize_requirements(reqs)

print("Structured Requirements:")

for r in structured:
    print(r)