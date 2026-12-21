
from collections import defaultdict


SENSITIVE_EVENTS = {
    "CreateAccessKey",
    "DeleteAccessKey",
    "CreateLoginProfile",
    "PutUserPolicy",
    "AttachUserPolicy",
    "StopLogging",
    "DeleteTrail"
}


def extract_ip_features(events):
    """
    Aggregate CloudTrail events by source IP
    and generate numerical ML features.
    """

    ip_groups = defaultdict(list)

    for event in events:
        ip = event.get("source_ip") or "Unknown"

        if ip == "Unknown":
            continue

        ip_groups[ip].append(event)

    feature_rows = []

    for ip, ip_events in ip_groups.items():

        usernames = {
            event.get("username")
            for event in ip_events
            if event.get("username") not in (None, "Unknown")
        }

        event_names = {
            event.get("event_name")
            for event in ip_events
            if event.get("event_name")
        }

        failed_logins = sum(
            1 for event in ip_events
            if (
                event.get("event_name") == "ConsoleLogin"
                and event.get("status") == "FAILED"
            )
        )

        sensitive_operations = sum(
            1 for event in ip_events
            if event.get("event_name") in SENSITIVE_EVENTS
        )

        regions = {
            event.get("region")
            for event in ip_events
            if event.get("region")
        }

        feature_rows.append({
            "source_ip": ip,
            "total_events": len(ip_events),
            "failed_logins": failed_logins,
            "sensitive_operations": sensitive_operations,
            "unique_users": len(usernames),
            "unique_event_types": len(event_names),
            "unique_regions": len(regions)
        })

    return feature_rows


if __name__ == "__main__":

    from backend.log_processor import process_cloudtrail_logs

    events = process_cloudtrail_logs(
        "sample_logs/cloudtrail_sample.json"
    )

    features = extract_ip_features(events)

    print("\nMACHINE LEARNING FEATURES")
    print("-------------------------")

    for row in features:
        print(row)
