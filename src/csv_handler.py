import csv
from pathlib import Path


def read_csv(file_path: str) -> list[dict]:
    """Read records from a CSV file."""

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"CSV file not found: {path}")

    with path.open("r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames:
            raise ValueError("CSV file is empty or has no headers.")

        return list(reader)


def write_csv(
    records: list[dict],
    file_path: str
) -> Path:
    """Export cleaned records into a CSV file."""

    if not records:
        raise ValueError("No records available to export.")

    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    fieldnames = list(records[0].keys())

    with path.open("w", encoding="utf-8-sig", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames,
            extrasaction="ignore"
        )

        writer.writeheader()
        writer.writerows(records)

    return path


def write_rejected_csv(
    rejected_records: list[dict],
    file_path: str
) -> Path:
    """Export rejected records with their validation errors."""

    if not rejected_records:
        raise ValueError("No rejected records available to export.")

    records = []

    for item in rejected_records:
        record = item["record"].copy()
        record["validation_errors"] = "; ".join(item["errors"])
        records.append(record)

    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    fieldnames = list(records[0].keys())

    with path.open("w", encoding="utf-8-sig", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(records)

    return path
