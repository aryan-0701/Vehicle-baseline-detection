def generate_vehicle_text(row):

    text = f"""
    {row['make']} {row['model']} {row['year']}
    engine displacement {row['engine_displacement']} liters
    {row['cylinders']} cylinders
    {row['transmission']} transmission
    {row['drivetrain']} drivetrain
    fuel efficiency {row['fuel_efficiency']} mpg
    fuel type {row['fuelType']}
    """

    return text.strip()