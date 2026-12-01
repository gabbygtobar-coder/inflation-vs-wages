"""Download public CPI and wage data from FRED as CSV files.

Usage:
    python src/fetch_data.py

Files are saved to data/raw/<SERIES_ID>.csv
"""

from pathlib import Path

import requests

# FRED series used in this project
SERIES = {
    "CPIAUCSL": "Consumer Price Index for All Urban Consumers: All Items (SA)",
    "AHETPI": "Average Hourly Earnings of Production and Nonsupervisory Employees, Total Private",
}

FRED_CSV_URL = "https://fred.stlouisfed.org/graph/fredgraph.csv?id={series_id}"
RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "raw"


def download_series(series_id: str, out_dir: Path = RAW_DIR) -> Path:
    """Download one FRED series as CSV and return the saved file path."""
    out_dir.mkdir(parents=True, exist_ok=True)
    url = FRED_CSV_URL.format(series_id=series_id)
    response = requests.get(url, timeout=30)
    response.raise_for_status()

    out_path = out_dir / f"{series_id}.csv"
    out_path.write_bytes(response.content)
    return out_path


def main() -> None:
    for series_id, description in SERIES.items():
        path = download_series(series_id)
        print(f"Saved {series_id} ({description}) to {path}")


if __name__ == "__main__":
    main()
