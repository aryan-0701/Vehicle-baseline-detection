import json

def load_requirements(file_path):

    with open(file_path,"r") as f:
        data = json.load(f)

    vehicle_name = data["vehicle_name"]
    requirements = data["requirements"]

    return vehicle_name, requirements


if __name__ == "__main__":

    vehicle, reqs = load_requirements("data/new_vehicle_requirements.json")

    print("Vehicle:", vehicle)
    print("Requirements:")

    for r in reqs:
        print("-", r)