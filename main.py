
from pathlib import Path
import csv
from calculate_total import calculate_total,find_highest,find_lowest

print("========== SolarSignal Report ==========")
def load_csv(file_path):
    records = []
    missing_count = 0
    invalid_count = 0

    with open(file_path, encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            timestamp = row["timestamp"]
            energy_value = row["energy_kwh"]
            if not timestamp  or not energy_value:
                missing_count += 1
                continue
            try:
                energy = float(energy_value)
            except ValueError:
                invalid_count += 1
                continue
            record = {
                "date": row["timestamp"],
                "energy_kwh": energy
            }

            records.append(record)

        print(f"Invalid row: {invalid_count}")
        print(f"Missing Row: {missing_count}")
        print(f"Total Data Loaded is :{len(records)}")


    return records


def main():
    project_folder = Path(
        r"D:\Trio Code\Python 1\SolarSignal Project V1"
    )

    subfile = project_folder / "data.csv"

    records = load_csv(subfile)
    total_energy = calculate_total(records)
    highest = find_highest(records)
    lowest = find_lowest(records)

    print(f"Total energy: {total_energy:.2f} kwh")
    print(f"Highest Energy: {highest['energy_kwh']} kwh")

    print(f"Date: {highest['date']}")
    print(f"Lowest Energy: {lowest['energy_kwh']} kwh")
    print(f"Date: {lowest['date']}")

    if records:
        avg = total_energy / len(records)
        print(f"Average energy: {avg:.2f} kwh")
    else:
        print(f"Loaded {len(records)} measurements")
    


if __name__ == "__main__":
    main()
print("========== SolarSignal Report End ==========")
