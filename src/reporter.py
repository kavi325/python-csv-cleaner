import json
from datetime import datetime
from pathlib import Path


def generate_report(
    statistics: dict,
    output_dir: str = "reports"
) -> Path:
    """
    Generate a JSON report containing cleaning statistics.
    """

    report_directory = Path(output_dir)
    report_directory.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    report_data = {
        "generated_at": datetime.now().isoformat(timespec="seconds"),
        "application": "Python CSV Cleaner",
        "statistics": statistics
    }

    report_path = report_directory / f"cleaning_report_{timestamp}.json"

    with report_path.open("w", encoding="utf-8") as file:
        json.dump(report_data, file, indent=4)

    return report_path
