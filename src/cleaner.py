from src.validator import (
    normalize_text,
    normalize_email,
    validate_required_fields,
    validate_email_field
)


def clean_records(
    records: list[dict],
    required_fields: list[str] | None = None,
    duplicate_field: str = "email"
) -> dict:
    """
    Clean customer records and remove duplicates.

    Args:
        records: List of CSV records.
        required_fields: Fields that must contain values.
        duplicate_field: Field used to identify duplicate records.

    Returns:
        Cleaned records, rejected records and statistics.
    """

    if required_fields is None:
        required_fields = ["name", "email"]

    cleaned_records = []
    rejected_records = []

    seen_values = set()

    duplicates_removed = 0
    invalid_records = 0

    for record in records:

        # Normalize all values
        cleaned_record = {
            key: normalize_text(value)
            for key, value in record.items()
        }

        # Normalize email separately
        if "email" in cleaned_record:
            cleaned_record["email"] = normalize_email(
                cleaned_record["email"]
            )

        # Validate required fields
        errors = validate_required_fields(
            cleaned_record,
            required_fields
        )

        # Validate email format
        email_errors = validate_email_field(cleaned_record)

        errors.extend(email_errors)

        # Validate duplicate detection field
        duplicate_value = cleaned_record.get(duplicate_field)

        if not duplicate_value:
            errors.append(
                f"Missing duplicate detection field: {duplicate_field}"
            )

        # Reject invalid records
        if errors:
            rejected_records.append({
                "record": cleaned_record,
                "errors": errors
            })

            invalid_records += 1
            continue

        # Remove duplicates using configurable field
        duplicate_key = duplicate_value.casefold()

        if duplicate_key in seen_values:
            duplicates_removed += 1
            continue

        seen_values.add(duplicate_key)

        cleaned_records.append(cleaned_record)

    statistics = {
        "total_records": len(records),
        "cleaned_records": len(cleaned_records),
        "invalid_records": invalid_records,
        "duplicates_removed": duplicates_removed,
        "rejected_records": len(rejected_records)
    }

    return {
        "cleaned_records": cleaned_records,
        "rejected_records": rejected_records,
        "statistics": statistics
    }
