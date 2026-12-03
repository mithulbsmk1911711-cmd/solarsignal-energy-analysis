
from pathlib import Path
import matplotlib.pyplot as plt
import csv
from datetime import datetime

from calculate_total import calculate_total, find_highest, find_lowest


def load_csv(file_path):
    records = []
    missing_count = 0
    invalid_count = 0

    with open(file_path, encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            timestamp = row["timestamp"]
            energy_value = row["energy_kwh"]

            if not timestamp or not energy_value:
                missing_count += 1
                continue

            try:
                energy = float(energy_value)
            except ValueError:
                invalid_count += 1
                continue

            record = {
                "date": timestamp,
                "energy_kwh": energy
            }

            records.append(record)

    # Print validation results once, after reading the file
    print(f"Invalid rows: {invalid_count}")
    print(f"Missing rows: {missing_count}")
    print(f"Total data loaded: {len(records)}")

    return records


def create_chart(records, output_path):
    timestamps = []
    energy_values = []

    for record in records:
        timestamp = datetime.strptime(
            record["date"],
            "%Y-%m-%d %H:%M:%S"
        )

        timestamps.append(timestamp)
        energy_values.append(record["energy_kwh"])

    fig, ax = plt.subplots(figsize=(12, 6))

    ax.plot(timestamps, energy_values)

    ax.set_xlabel("Timestamp")
    ax.set_ylabel("Energy (kWh)")
    ax.set_title("SolarSignal - Energy Measurements")

    fig.autofmt_xdate()
    fig.tight_layout()

    fig.savefig(output_path, dpi=300)
    print(f"Chart saved to: {output_path}")

    plt.show()





def main():
    project_folder = Path(
        r"D:\Trio Code\Python 1\SolarSignal Project V1"
    )

    data_file = project_folder / "data.csv"
    chart_file = project_folder / "solarsignal_energy_chart.png"

    print("========== SolarSignal Report ==========")

    records = load_csv(data_file)

    if not records:
        print("No valid measurements found.")
        return

    total_energy = calculate_total(records)
    highest = find_highest(records)
    lowest = find_lowest(records)

    average = total_energy / len(records)

    print(f"Total energy: {total_energy:.2f} kWh")
    print(f"Highest energy: {highest['energy_kwh']} kWh")
    print(f"Date: {highest['date']}")
    print(f"Lowest energy: {lowest['energy_kwh']} kWh")
    print(f"Date: {lowest['date']}")
    print(f"Average energy: {average:.2f} kWh")

    create_chart(records, chart_file)

    print("========== SolarSignal Report End ==========")


if __name__ == "__main__":
    main()
