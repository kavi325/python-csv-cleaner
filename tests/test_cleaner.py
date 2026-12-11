import unittest

from src.cleaner import clean_records
from src.validator import is_valid_email, normalize_email


class TestCSVCleaner(unittest.TestCase):

    def setUp(self):
        self.records = [
            {"name": " John Doe ", "email": " JOHN@EXAMPLE.COM "},
            {"name": "Jane Smith", "email": "jane@example.com"},
            {"name": "John Duplicate", "email": "john@example.com"},
            {"name": "", "email": "invalid-email"}
        ]

    def test_email_validation(self):
        self.assertTrue(is_valid_email("test@example.com"))
        self.assertFalse(is_valid_email("invalid-email"))

    def test_email_normalization(self):
        self.assertEqual(
            normalize_email(" TEST@EXAMPLE.COM "),
            "test@example.com"
        )

    def test_clean_record_count(self):
        result = clean_records(self.records)
        self.assertEqual(len(result["cleaned_records"]), 2)

    def test_duplicate_removal(self):
        result = clean_records(self.records)
        self.assertEqual(
            result["statistics"]["duplicates_removed"], 1
        )

    def test_invalid_record_detection(self):
        result = clean_records(self.records)
        self.assertEqual(
            result["statistics"]["invalid_records"], 1
        )

    def test_statistics(self):
        result = clean_records(self.records)
        stats = result["statistics"]

        self.assertEqual(stats["total_records"], 4)
        self.assertEqual(stats["cleaned_records"], 2)
        self.assertEqual(stats["rejected_records"], 1)


    def test_custom_duplicate_field(self):

        records = [
            {"name": "John", "email": "john@example.com", "customer_id": "101"},
            {"name": "Jane", "email": "jane@example.com", "customer_id": "102"},
            {"name": "John Duplicate", "email": "duplicate@example.com", "customer_id": "101"}
        ]

        result = clean_records(
            records,
            duplicate_field="customer_id"
        )

        self.assertEqual(
            len(result["cleaned_records"]), 2
        )

        self.assertEqual(
            result["statistics"]["duplicates_removed"], 1
        )

if __name__ == "__main__":
    unittest.main()