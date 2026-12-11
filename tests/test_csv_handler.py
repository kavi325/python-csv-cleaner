import unittest
import tempfile
import csv

from pathlib import Path

from src.csv_handler import (
    read_csv,
    write_csv,
    write_rejected_csv
)


class TestCSVHandler(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.base_path = Path(self.temp_dir.name)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_read_csv(self):
        file_path = self.base_path / "input.csv"

        file_path.write_text(
            "name,email\nJohn,john@example.com\n",
            encoding="utf-8"
        )

        records = read_csv(str(file_path))

        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]["name"], "John")

    def test_missing_file(self):
        file_path = self.base_path / "missing.csv"

        with self.assertRaises(FileNotFoundError):
            read_csv(str(file_path))

    def test_write_csv(self):
        records = [
            {"name": "John", "email": "john@example.com"}
        ]

        file_path = self.base_path / "output.csv"

        result = write_csv(records, str(file_path))

        self.assertTrue(result.exists())

        with result.open(encoding="utf-8-sig", newline="") as file:
            exported = list(csv.DictReader(file))

        self.assertEqual(exported[0]["name"], "John")

    def test_write_rejected_csv(self):
        rejected = [
            {
                "record": {
                    "name": "",
                    "email": "invalid"
                },
                "errors": ["Missing name", "Invalid email"]
            }
        ]

        file_path = self.base_path / "rejected.csv"

        result = write_rejected_csv(
            rejected,
            str(file_path)
        )

        self.assertTrue(result.exists())

        with result.open(encoding="utf-8-sig", newline="") as file:
            exported = list(csv.DictReader(file))

        self.assertIn(
            "Missing name",
            exported[0]["validation_errors"]
        )


if __name__ == "__main__":
    unittest.main()
