
import requests
import math
from datetime import datetime
from statistics import mean
import matplotlib.dates as mdates
import matplotlib.pyplot as plt

API_URL = "https://services.swpc.noaa.gov/products/noaa-planetary-k-index.json"



def fetch_kp_data():
    response = requests.get(API_URL, timeout=15)
    response.raise_for_status()

    data = response.json()

    measurements = []

    for row in data:
        try:
            kp_value = float(row["Kp"])

            if not math.isfinite(kp_value):
                continue

            measurements.append({
                "timestamp": row["time_tag"],
                "kp": kp_value
            })

        except (ValueError, KeyError):
            continue

    return measurements



def create_kp_chart(records):
    timestamps = []
    kp_values = []

    # Convert timestamp strings into datetime objects
    for record in records:
        timestamp = datetime.strptime(
            record["timestamp"],
            "%Y-%m-%dT%H:%M:%S"
        )

        timestamps.append(timestamp)
        kp_values.append(record["kp"])

    # Calculate important statistics
    average_kp = mean(kp_values)
    highest_kp = max(kp_values)

    peak_index = kp_values.index(highest_kp)
    peak_time = timestamps[peak_index]

    # Create figure
    fig, ax = plt.subplots(figsize=(13, 7))

    # Main line
    ax.plot(
        timestamps,
        kp_values,
        color="#2471A3",
        linewidth=2,
        marker="o",
        markersize=4,
        label="Kp measurements"
    )

    # Average reference line
    ax.axhline(
        average_kp,
        color="#E67E22",
        linestyle="--",
        linewidth=1.5,
        label=f"Average Kp: {average_kp:.2f}"
    )

    # Peak annotation
    ax.annotate(
        f"Peak: {highest_kp:.2f}",
        xy=(peak_time, highest_kp),
        xytext=(15, 15),
        textcoords="offset points",
        arrowprops=dict(arrowstyle="->")
    )

    # Axis formatting
    ax.set_ylim(0, 9)
    ax.set_ylabel("Planetary Kp Index")
    ax.set_xlabel("Date and Time (UTC)")

    locator = mdates.AutoDateLocator(minticks=5, maxticks=8)
    formatter = mdates.ConciseDateFormatter(locator)

    ax.xaxis.set_major_locator(locator)
    ax.xaxis.set_major_formatter(formatter)

    # Title
    start_date = timestamps[0].strftime("%d %b %Y")
    end_date = timestamps[-1].strftime("%d %b %Y")

    ax.set_title(
        f"SolarSignal | Geomagnetic Activity\n"
        f"{start_date} – {end_date}",
        fontsize=15,
        fontweight="bold"
    )

    # Professional styling
    ax.grid(axis="y", alpha=0.25)
    ax.legend(loc="upper left")

    fig.tight_layout()

    fig.savefig("noaa_kp_chart.png", dpi=300, bbox_inches="tight")

    plt.show()






def main():
    records = fetch_kp_data()

    if not records:
        print("No valid Kp measurements found.")
        return

    print("Valid measurements:", len(records))
    print("Latest measurement:", records[-1])
    create_kp_chart(records)

if __name__ == "__main__":
    main()
