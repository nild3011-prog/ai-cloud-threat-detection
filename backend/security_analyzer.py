
from collections import Counter, defaultdict


SENSITIVE_EVENTS = {
    "CreateAccessKey",
    "DeleteAccessKey",
    "CreateLoginProfile",
    "PutUserPolicy",
    "AttachUserPolicy",
    "StopLogging",
    "DeleteTrail"
}


def get_severity(risk_score):
    if risk_score >= 70:
        return "HIGH"
    elif risk_score >= 40:
        return "MEDIUM"
    return "LOW"


def analyze_events(
    events,
    failed_login_threshold=3,
    geographic_region_threshold=5
):
    """
    Analyze processed CloudTrail events and
    generate security alerts.
    """

    alerts = []

    # Rule 1: Detect repeated failed logins.
    failed_ips = Counter(
        event.get("source_ip") or "Unknown"
        for event in events
        if (
            event.get("event_name") == "ConsoleLogin"
            and event.get("status") == "FAILED"
        )
    )

    for source_ip, attempts in failed_ips.items():

        if source_ip != "Unknown" and attempts >= failed_login_threshold:

            risk_score = 70

            alerts.append({
                "rule_id": "AUTH-001",
                "alert_type": "Repeated Failed Login",
                "source_ip": source_ip,
                "attempts": attempts,
                "risk_score": risk_score,
                "severity": get_severity(risk_score),
                "description": (
                    f"{attempts} failed login attempts "
                    f"detected from {source_ip}"
                )
            })

    # Rule 2: Detect sensitive AWS operations.
    for event in events:

        event_name = event.get("event_name")

        if event_name in SENSITIVE_EVENTS:

            risk_score = 50

            alerts.append({
                "rule_id": "IAM-001",
                "alert_type": "Sensitive AWS Operation",
                "source_ip": event.get("source_ip") or "Unknown",
                "attempts": 1,
                "risk_score": risk_score,
                "severity": get_severity(risk_score),
                "description": (
                    f"Sensitive operation detected: {event_name}"
                )
            })

    # Rule 3: Detect activity across many geographic regions.
    ip_regions = defaultdict(set)

    for event in events:

        source_ip = event.get("source_ip")
        region = event.get("region")

        if (
            source_ip
            and source_ip != "Unknown"
            and region
            and region != "Unknown"
        ):
            ip_regions[source_ip].add(region)

    for source_ip, regions in ip_regions.items():

        unique_region_count = len(regions)

        if unique_region_count >= geographic_region_threshold:

            risk_score = 60

            alerts.append({
                "rule_id": "GEO-001",
                "alert_type": "Unusual Geographic Activity",
                "source_ip": source_ip,
                "attempts": unique_region_count,
                "risk_score": risk_score,
                "severity": get_severity(risk_score),
                "description": (
                    f"Activity detected from {unique_region_count} "
                    f"unique AWS regions for IP {source_ip}"
                )
            })

    return alerts


if __name__ == "__main__":

    from backend.log_processor import process_cloudtrail_logs

    input_file = "sample_logs/cloudtrail_sample.json"

    events = process_cloudtrail_logs(input_file)

    alerts = analyze_events(events)

    print("\nSECURITY ANALYSIS RESULTS")
    print("-------------------------")

    if not alerts:
        print("No suspicious activities detected.")

    for alert in alerts:
        print(f"\nAlert: {alert['alert_type']}")
        print(f"Rule ID: {alert['rule_id']}")
        print(f"Severity: {alert['severity']}")
        print(f"Risk Score: {alert['risk_score']}")
        print(f"Description: {alert['description']}")
