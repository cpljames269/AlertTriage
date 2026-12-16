import csv
from collections import defaultdict
from pathlib import Path

ALERT_FILE = Path("sample_alerts.csv")
OUTPUT_FILE = Path("alert_summary.csv")

# Define severity levels for sorting
SEVERITY_LEVELS = {"Critical": 3, "High": 2, "Medium": 1, "Low": 0}


def read_alerts(file_path):
    alerts = []
    with open(file_path, "r", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            alerts.append(row)
    return alerts


def categorize_alerts(alerts):
    severity_counts = defaultdict(int)
    alert_types = defaultdict(int)
    high_priority_alerts = []

    for alert in alerts:
        severity = alert["severity"]
        alert_type = alert["alert_type"]
        severity_counts[severity] += 1
        alert_types[alert_type] += 1

        if SEVERITY_LEVELS.get(severity, 0) >= 2:  # High or Critical
            high_priority_alerts.append(alert)

    return severity_counts, alert_types, high_priority_alerts


def print_summary(severity_counts, alert_types, high_priority_alerts):
    print("\n=== Alert Triage Summary ===\n")

    print("Alerts by Severity:")
    for sev, count in severity_counts.items():
        print(f"  {sev}: {count}")

    print("\nAlerts by Type:")
    for atype, count in alert_types.items():
        print(f"  {atype}: {count}")

    print(f"\nHigh-Priority Alerts ({len(high_priority_alerts)}):")
    for alert in high_priority_alerts:
        print(
            f"  {alert['timestamp']} | {alert['alert_type']} | {alert['source_ip']} -> {alert['destination_ip']} | {alert['description']}"
        )


def write_csv_summary(severity_counts, alert_types, high_priority_alerts):
    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.writer(csvfile)

        writer.writerow(["Metric", "Value"])
        for sev, count in severity_counts.items():
            writer.writerow([f"Severity: {sev}", count])

        writer.writerow([])
        for atype, count in alert_types.items():
            writer.writerow([f"Type: {atype}", count])

        writer.writerow([])
        writer.writerow(["High-Priority Alerts"])
        writer.writerow(["Timestamp", "Type", "Source IP", "Destination IP", "Description"])
        for alert in high_priority_alerts:
            writer.writerow([
                alert["timestamp"],
                alert["alert_type"],
                alert["source_ip"],
                alert["destination_ip"],
                alert["description"],
            ])


if __name__ == "__main__":
    if not ALERT_FILE.exists():
        print(f"Alert file {ALERT_FILE} not found.")
        exit(1)

    alerts = read_alerts(ALERT_FILE)
    severity_counts, alert_types, high_priority_alerts = categorize_alerts(alerts)
    print_summary(severity_counts, alert_types, high_priority_alerts)
    write_csv_summary(severity_counts, alert_types, high_priority_alerts)
    print(f"\nAlert summary written to {OUTPUT_FILE}")
