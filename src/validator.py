import re
from typing import Any


def normalize_text(value: Any) -> str:
    """Remove unnecessary whitespace from a value."""
    if value is None:
        return ""

    return str(value).strip()


def normalize_email(email: Any) -> str:
    """Normalize an email address."""
    return normalize_text(email).lower()


def is_valid_email(email: str) -> bool:
    """Check whether an email address has a valid basic format."""
    pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"

    return bool(re.fullmatch(pattern, email))


def validate_required_fields(
    row: dict,
    required_fields: list[str]
) -> list[str]:
    """Identify missing required fields in a CSV row."""

    errors = []

    for field in required_fields:
        value = normalize_text(row.get(field))

        if not value:
            errors.append(f"Missing required field: {field}")

    return errors


def validate_email_field(row: dict) -> list[str]:
    """Validate the email field in a customer record."""

    email = normalize_email(row.get("email"))

    if not email:
        return ["Missing email address"]

    if not is_valid_email(email):
        return ["Invalid email address"]

    return []
