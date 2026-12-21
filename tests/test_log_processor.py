
import unittest
from pathlib import Path

from backend.log_processor import process_cloudtrail_logs


class TestCloudTrailProcessor(unittest.TestCase):

    def setUp(self):
        self.sample_file = (
            Path(__file__).resolve().parent.parent
            / "sample_logs"
            / "cloudtrail_sample.json"
        )

    def test_process_three_events(self):
        events = process_cloudtrail_logs(self.sample_file)

        self.assertEqual(len(events), 3)

    def test_successful_event(self):
        events = process_cloudtrail_logs(self.sample_file)

        self.assertEqual(events[0]["status"], "SUCCESS")
        self.assertEqual(events[0]["username"], "test-user-1")

    def test_failed_event(self):
        events = process_cloudtrail_logs(self.sample_file)

        self.assertEqual(events[1]["status"], "FAILED")
        self.assertEqual(
            events[1]["error_code"],
            "FailedAuthentication"
        )

    def test_missing_file(self):
        missing_file = Path("nonexistent_file.json")

        with self.assertRaises(FileNotFoundError):
            process_cloudtrail_logs(missing_file)


if __name__ == "__main__":
    unittest.main()
