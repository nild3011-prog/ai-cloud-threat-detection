
import json
import csv
from pathlib import Path


def process_cloudtrail_logs(file_path):
    """
    Read CloudTrail JSON logs and extract
    important security-related information.
    """

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(
            f"Log file not found: {file_path}"
        )

    with file_path.open("r", encoding="utf-8") as file:
        data = json.load(file)

    records = data.get("Records", [])
    processed_events = []

    for event in records:

        identity = event.get("userIdentity", {})

        username = (
            identity.get("userName")
            or identity.get("principalId")
            or identity.get("arn")
            or "Unknown"
        )

        error_code = event.get("errorCode")

        processed_event = {
            "timestamp": event.get("eventTime"),
            "username": username,
            "event_name": event.get("eventName"),
            "source_ip": event.get("sourceIPAddress"),
            "region": event.get("awsRegion"),
            "error_code": error_code,
            "status": "FAILED" if error_code else "SUCCESS"
        }

        processed_events.append(processed_event)

    return processed_events


def export_to_csv(events, output_path):

    if not events:
        print("No events available to export.")
        return

    fieldnames = list(events[0].keys())

    with open(output_path, "w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(events)

    print(f"Processed events exported to: {output_path}")


if __name__ == "__main__":

    input_file = "sample_logs/cloudtrail_sample.json"
    output_file = "sample_logs/processed_events.csv"

    events = process_cloudtrail_logs(input_file)

    print("\nCLOUDTRAIL LOG PROCESSING RESULTS")
    print("--------------------------------")

    for event in events:
        print(event)

    export_to_csv(events, output_file)
