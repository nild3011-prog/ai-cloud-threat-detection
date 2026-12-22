
from backend.log_processor import process_cloudtrail_logs
from backend.security_analyzer import analyze_events
from ml.feature_engineering import extract_ip_features
from ml.predict_anomaly import predict_anomaly


def run_threat_detection(file_path):
    # Step 1: Process CloudTrail logs
    events = process_cloudtrail_logs(file_path)

    # Step 2: Run rule-based detection
    rule_alerts = analyze_events(events)

    # Step 3: Extract IP-based features
    ip_features = extract_ip_features(events)

    # Step 4: Run ML anomaly detection
    ml_alerts = []

    for item in ip_features:
        features = item.copy()
        source_ip = features.pop("source_ip")

        prediction = predict_anomaly(features)

        if prediction["prediction"] == "ANOMALY":
            ml_alerts.append({
                "source_ip": source_ip,
                "prediction": prediction["prediction"],
                "anomaly_score": prediction["anomaly_score"]
            })

    return {
        "total_events": len(events),
        "rule_alerts": rule_alerts,
        "ml_alerts": ml_alerts
    }


if __name__ == "__main__":
    import json

    log_file = "sample_logs/cloudtrail_sample.json"

    report = run_threat_detection(log_file)

    print("\n========== CLOUD SECURITY REPORT ==========")
    print("Total Events:", report["total_events"])

    print("\nRule-Based Alerts:")
    print(json.dumps(report["rule_alerts"], indent=4))

    print("\nML-Based Alerts:")
    print(json.dumps(report["ml_alerts"], indent=4))
