import pandas as pd

# Load dataset
df = pd.read_csv("data/vehicles.csv", low_memory=False)

print("Original shape:", df.shape)

# Select useful engineering columns
columns_needed = [
    "make",
    "model",
    "year",
    "displ",
    "cylinders",
    "trany",
    "drive",
    "comb08",
    "fuelType"
]

df = df[columns_needed]

print("After column filtering:", df.shape)

# Rename columns to engineering-friendly names
df = df.rename(columns={
    "displ": "engine_displacement",
    "trany": "transmission",
    "drive": "drivetrain",
    "comb08": "fuel_efficiency"
})

# Remove missing values
df = df.dropna()

print("After removing NA:", df.shape)

# Normalize transmission
df["transmission"] = df["transmission"].str.lower()

df["transmission"] = df["transmission"].apply(
    lambda x: "Automatic" if "auto" in x else "Manual"
)

# Normalize drivetrain
df["drivetrain"] = df["drivetrain"].str.lower()

def normalize_drive(x):
    if "front" in x:
        return "FWD"
    elif "rear" in x:
        return "RWD"
    elif "all" in x:
        return "AWD"
    elif "4" in x:
        return "4WD"
    return "Unknown"

df["drivetrain"] = df["drivetrain"].apply(normalize_drive)

# Remove duplicates
df = df.drop_duplicates()

print("Final cleaned dataset:", df.shape)

# Save cleaned dataset
df.to_csv("data/historical_vehicle_specs.csv", index=False)

print("Saved cleaned dataset to data/historical_vehicle_specs.csv")