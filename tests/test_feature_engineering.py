
import unittest

from ml.feature_engineering import extract_ip_features


class TestFeatureEngineering(unittest.TestCase):

    def test_ip_grouping(self):

        events = [
            {
                "source_ip": "192.0.2.10",
                "event_name": "ConsoleLogin",
                "status": "SUCCESS",
                "username": "user1",
                "region": "ap-south-1"
            },
            {
                "source_ip": "192.0.2.10",
                "event_name": "ConsoleLogin",
                "status": "FAILED",
                "username": "user1",
                "region": "ap-south-1"
            }
        ]

        features = extract_ip_features(events)

        self.assertEqual(len(features), 1)
        self.assertEqual(features[0]["total_events"], 2)
        self.assertEqual(features[0]["failed_logins"], 1)

    def test_sensitive_operation_count(self):

        events = [
            {
                "source_ip": "192.0.2.15",
                "event_name": "CreateAccessKey",
                "status": "SUCCESS",
                "username": "user1",
                "region": "ap-south-1"
            }
        ]

        features = extract_ip_features(events)

        self.assertEqual(
            features[0]["sensitive_operations"], 1
        )

    def test_unknown_ip_is_skipped(self):

        events = [
            {
                "source_ip": None,
                "event_name": "ConsoleLogin",
                "status": "SUCCESS",
                "username": "user1",
                "region": "ap-south-1"
            }
        ]

        features = extract_ip_features(events)

        self.assertEqual(len(features), 0)


if __name__ == "__main__":
    unittest.main()
