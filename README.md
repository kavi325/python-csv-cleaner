# Python CSV Cleaner

A Python-based CSV data cleaning and validation tool that automates customer record processing, removes duplicate entries, validates email addresses, and generates cleaning reports.

## Features

- Import customer records from CSV files.
- Normalize text values and email addresses.
- Validate required fields.
- Validate email address formats.
- Remove duplicate records.
- Support custom duplicate detection fields.
- Export cleaned records into CSV files.
- Export rejected records with validation errors.
- Generate JSON cleaning reports.
- Automated unit testing using Python `unittest`.

## Technologies Used

- Python 3
- CSV
- JSON
- Regular Expressions
- pathlib
- unittest
- Git & GitHub

## Project Structure

```text
python-csv-cleaner/
├── data/
│   ├── input/
│   └── output/
├── reports/
├── src/
│   ├── __init__.py
│   ├── cleaner.py
│   ├── csv_handler.py
│   ├── reporter.py
│   └── validator.py
├── tests/
│   ├── test_cleaner.py
│   ├── test_csv_handler.py
│   └── test_reporter.py
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/kavi325/python-csv-cleaner
```

Navigate into the project directory:

```bash
cd python-csv-cleaner
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Place your CSV file inside:

```text
data/input/
```

Run the application:

```bash
python main.py
```

The application processes the records and generates:

- Cleaned CSV records.
- Rejected CSV records with validation errors.
- JSON cleaning statistics.

Generated files are saved in the respective output and reports directories.

## Running Tests

Run the complete test suite:

```bash
python -m unittest discover -s tests -v
```

## Test Results

The project currently includes 12 automated unit tests covering:

- Email validation.
- Email normalization.
- Record cleaning.
- Duplicate removal.
- Custom duplicate detection.
- CSV importing and exporting.
- Rejected record handling.
- JSON report generation.

All 12 tests currently pass.

## Future Improvements

- Support for larger CSV datasets.
- Additional validation rules.
- Configurable cleaning options.
- Improved reporting and logging.
- Command-line argument support.

## Author

K.G.K.N.Kaleekotuwa
Developed as a personal Python software engineering portfolio project.