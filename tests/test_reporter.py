import unittest
import tempfile
import json

from pathlib import Path

from src.reporter import generate_report


class TestReporter(unittest.TestCase):

    def test_report_generation(self):

        with tempfile.TemporaryDirectory() as temp_dir:

            statistics = {
                "total_records": 5,
                "cleaned_records": 3,
                "invalid_records": 1,
                "duplicates_removed": 1,
                "rejected_records": 1
            }

            report_path = generate_report(
                statistics,
                temp_dir
            )

            self.assertTrue(report_path.exists())

            with report_path.open(
                "r",
                encoding="utf-8"
            ) as file:
                report = json.load(file)

            self.assertEqual(
                report["statistics"]["total_records"],
                5
            )

            self.assertEqual(
                report["application"],
                "Python CSV Cleaner"
            )


if __name__ == "__main__":
    unittest.main()
