import csv
from datetime import datetime


def calculate_traffic_density(vehicle_count):
    """Classify traffic density using the entered vehicle count."""
    if vehicle_count <= 10:
        return "Low"
    elif vehicle_count <= 30:
        return "Moderate"
    return "High"


def save_report(location, vehicles, density, status):
    """Append a traffic report to traffic_report.csv."""
    filename = "traffic_report.csv"

    try:
        with open(filename, "x", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(
                ["Date", "Location", "Vehicles", "Density", "Status"]
            )
    except FileExistsError:
        pass

    with open(filename, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            location,
            vehicles,
            density,
            status,
        ])

    print("\nTraffic report saved successfully!")


def monitor_traffic():
    print("\n===== SMART TRAFFIC MONITOR =====")
    location = input("Enter road/location name: ").strip()

    try:
        vehicles = int(input("Enter number of vehicles: "))

        if vehicles < 0:
            print("Vehicle count cannot be negative.")
            return

        density = calculate_traffic_density(vehicles)

        if density == "Low":
            status = "Normal Traffic"
        elif density == "Moderate":
            status = "Moderate Traffic"
        else:
            status = "Heavy Traffic"

        print("\n----- TRAFFIC REPORT -----")
        print("Location:", location)
        print("Vehicle Count:", vehicles)
        print("Traffic Density:", density)
        print("Traffic Status:", status)

        save_report(location, vehicles, density, status)

    except ValueError:
        print("Please enter a valid whole number.")


def main():
    while True:
        print("\n===== SMART TRAFFIC MONITOR =====")
        print("1. Monitor Traffic")
        print("2. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            monitor_traffic()
        elif choice == "2":
            print("Thank you for using Smart Traffic Monitor!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
