
def calculate_total(records):
    total = 0.0

    for record in records:
        energy = record["energy_kwh"]
        total += energy

    return total
def find_highest(records):
    highest = records[0]

    for record in records:
        if record["energy_kwh"] > highest["energy_kwh"]:
            highest = record
    return highest
def find_lowest(records):
    lowest = records[0]

    for record in records:
        if record["energy_kwh"] > lowest["energy_kwh"]:
            highest = record
    return lowest
