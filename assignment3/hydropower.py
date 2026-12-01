
# Function 1: Calculate power in kW
def power_kw(flow, head, efficiency=0.85):
    power = 9.81 * flow * head * efficiency
    return power


# Function 2: Calculate daily energy in MWh
def daily_energy_mwh(power, hours=24):
    energy = power * hours / 1000
    return energy


# Function 3: Identify plant type
def plant_type(power):
    if power < 100:
        return "Micro"
    elif power < 1000:
        return "Mini"
    elif power < 10000:
        return "Small"
    else:
        return "Large"


# Given plant data
plants = [
    ("Upper Valley", 12.0, 140),
    ("Hill Stream", 0.5, 30),
    ("Village Micro", 0.08, 25)
]

# Calculate for each plant
for name, flow, head in plants:
    power = power_kw(flow, head)
    energy = daily_energy_mwh(power)

    print(name, round(power, 1), "kW",
          plant_type(power),
          round(energy, 2), "MWh/day")


# Calculate Village Micro with 70% efficiency
power = power_kw(0.08, 25, 0.70)

print("Village Micro at 70% efficiency:",
      round(power, 1), "kW")
 