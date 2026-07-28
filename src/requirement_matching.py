import pandas as pd


def evaluate_requirement(vehicle_row, requirement):

    param = requirement["parameter"]
    operator = requirement["operator"]
    value = requirement["value"]

    vehicle_value = vehicle_row[param]

    if operator == ">":
        return vehicle_value > value

    if operator == "<":
        return vehicle_value < value

    if operator == "=":
        return str(vehicle_value).lower() == str(value).lower()

    if operator == "contains_any":
        vehicle_value_lower = str(vehicle_value).lower()
        return any(keyword in vehicle_value_lower for keyword in value)

    return False


def match_requirements(vehicle_specs, requirements):

    results = []

    total_requirements = len(requirements)

    for idx, row in vehicle_specs.iterrows():

        matched = 0

        for req in requirements:

            if evaluate_requirement(row, req):
                matched += 1

        score = matched / total_requirements

        results.append({
            "make": row["make"],
            "model": row["model"],
            "year": row["year"],
            "match_score": score
        })

    results_df = pd.DataFrame(results)

    return results_df