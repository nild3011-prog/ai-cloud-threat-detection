
import unittest

from backend.security_analyzer import analyze_events, get_severity


class TestSecurityAnalyzer(unittest.TestCase):

    def test_repeated_failed_logins(self):

        events = [
            {
                "event_name": "ConsoleLogin",
                "status": "FAILED",
                "source_ip": "192.0.2.10"
            }
            for _ in range(3)
        ]

        alerts = analyze_events(events)

        self.assertEqual(len(alerts), 1)
        self.assertEqual(
            alerts[0]["alert_type"],
            "Repeated Failed Login"
        )
        self.assertEqual(alerts[0]["severity"], "HIGH")

    def test_sensitive_operation(self):

        events = [
            {
                "event_name": "CreateAccessKey",
                "status": "SUCCESS",
                "source_ip": "192.0.2.15"
            }
        ]

        alerts = analyze_events(events)

        self.assertEqual(len(alerts), 1)
        self.assertEqual(alerts[0]["severity"], "MEDIUM")

    def test_no_repeated_login_alert_below_threshold(self):

        events = [
            {
                "event_name": "ConsoleLogin",
                "status": "FAILED",
                "source_ip": "192.0.2.10"
            }
            for _ in range(2)
        ]

        alerts = analyze_events(events)

        self.assertEqual(len(alerts), 0)

    def test_severity_calculation(self):

        self.assertEqual(get_severity(80), "HIGH")
        self.assertEqual(get_severity(50), "MEDIUM")
        self.assertEqual(get_severity(20), "LOW")


if __name__ == "__main__":
    unittest.main()
