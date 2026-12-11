import argparse
from pathlib import Path

from src.csv_handler import (
    read_csv,
    write_csv,
    write_rejected_csv
)
from src.cleaner import clean_records
from src.reporter import generate_report


def run_cleaner(input_file: str) -> None:
    """Run the complete CSV cleaning workflow."""

    print("\n================================")
    print("       PYTHON CSV CLEANER")
    print("================================\n")

    try:
        # Step 1: Import CSV
        print("[1/5] Importing CSV file...")
        records = read_csv(input_file)
        print(f"      Imported {len(records)} records.")

        # Step 2: Clean and validate
        print("\n[2/5] Cleaning and validating records...")
        result = clean_records(records)

        cleaned = result["cleaned_records"]
        rejected = result["rejected_records"]
        statistics = result["statistics"]

        # Step 3: Export cleaned records
        print("\n[3/5] Exporting cleaned records...")
        if cleaned:
            clean_path = write_csv(
                cleaned,
                "data/output/cleaned_customers.csv"
            )
            print(f"      Saved: {clean_path}")
        else:
            print("      No valid records to export.")

        # Step 4: Export rejected records
        print("\n[4/5] Exporting rejected records...")
        if rejected:
            rejected_path = write_rejected_csv(
                rejected,
                "data/output/rejected_customers.csv"
            )
            print(f"      Saved: {rejected_path}")
        else:
            print("      No rejected records.")

        # Step 5: Generate report
        print("\n[5/5] Generating cleaning report...")
        report_path = generate_report(statistics)
        print(f"      Saved: {report_path}")

        # Final summary
        print("\n================================")
        print("          SUMMARY")
        print("================================")

        for key, value in statistics.items():
            print(f"{key.replace('_', ' ').title():25}: {value}")

        print("\nCleaning completed successfully!")

    except (FileNotFoundError, ValueError, OSError) as error:
        print(f"\nERROR: {error}")


def main():
    parser = argparse.ArgumentParser(
        description="Clean and validate CSV customer data."
    )

    parser.add_argument(
        "input",
        nargs="?",
        default="data/input/customers.csv",
        help="Path to the input CSV file."
    )

    args = parser.parse_args()

    run_cleaner(args.input)


if __name__ == "__main__":
    main()
