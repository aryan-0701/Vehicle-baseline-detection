import re
import warnings


def normalize_requirements(requirements):

    structured = []

    for r in requirements:

        original = r
        r = r.lower()
        matched = False

        if "engine displacement" in r:

            value = float(re.findall(r'\d+\.?\d*', r)[0])

            structured.append({
                "parameter": "engine_displacement",
                "operator": ">",
                "value": value
            })
            matched = True

        elif "fuel efficiency" in r:

            value = int(re.findall(r'\d+', r)[0])

            structured.append({
                "parameter": "fuel_efficiency",
                "operator": ">",
                "value": value
            })
            matched = True

        elif "automatic" in r:

            structured.append({
                "parameter": "transmission",
                "operator": "=",
                "value": "Automatic"
            })
            matched = True

        elif "manual" in r:

            structured.append({
                "parameter": "transmission",
                "operator": "=",
                "value": "Manual"
            })
            matched = True

        elif "front wheel" in r or "fwd" in r:

            structured.append({
                "parameter": "drivetrain",
                "operator": "=",
                "value": "FWD"
            })
            matched = True

        elif "rear wheel" in r or "rwd" in r:

            structured.append({
                "parameter": "drivetrain",
                "operator": "=",
                "value": "RWD"
            })
            matched = True

        elif "all wheel" in r or "awd" in r:

            structured.append({
                "parameter": "drivetrain",
                "operator": "=",
                "value": "AWD"
            })
            matched = True

        elif "four wheel" in r or "4 wheel" in r or "4wd" in r:

            structured.append({
                "parameter": "drivetrain",
                "operator": "=",
                "value": "4WD"
            })
            matched = True

        elif "diesel" in r:

            structured.append({
                "parameter": "fuelType",
                "operator": "contains_any",
                "value": ["diesel"]
            })
            matched = True

        elif "gasoline" in r:

            # The historical dataset never stores a literal "Gasoline" value.
            # Actual EPA fuelType values are things like "Regular", "Premium",
            # "Midgrade", "Gasoline or E85", etc. A vehicle counts as running
            # on gasoline if its fuelType contains any of these keywords
            # (this also naturally excludes Diesel- and CNG-only vehicles).
            structured.append({
                "parameter": "fuelType",
                "operator": "contains_any",
                "value": ["regular", "premium", "midgrade", "gasoline"]
            })
            matched = True

        if not matched:
            warnings.warn(
                f"Requirement not recognized and was SKIPPED (does not "
                f"contribute to match scoring): '{original}'"
            )

    return structured