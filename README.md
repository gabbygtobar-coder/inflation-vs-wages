# Inflation vs. Wages

**Status: In progress.** This is a personal data analysis project I'm building in Python and SQL. There are no results yet.

## Goal

Find out whether U.S. wages have kept up with inflation since 2000 by comparing the Consumer Price Index (CPI) with average hourly earnings, then write up what the data shows with charts.

## Questions this project will answer

1. How much have consumer prices (CPI) risen since 2000?
2. How much have average hourly earnings for production and nonsupervisory workers risen over the same period?
3. What do real (inflation-adjusted) wages look like over time?
4. During which periods did wage growth fall behind inflation, and during which did it pull ahead?
5. How did major events (the 2008 recession, COVID-19, the 2021 to 2023 inflation spike) show up in real wages?

## Data sources

All data is public and comes from the U.S. Bureau of Labor Statistics (BLS), accessed through FRED (Federal Reserve Bank of St. Louis).

| Series | Description | Link |
|---|---|---|
| `CPIAUCSL` | Consumer Price Index for All Urban Consumers: All Items, seasonally adjusted, monthly | https://fred.stlouisfed.org/series/CPIAUCSL |
| `AHETPI` | Average Hourly Earnings of Production and Nonsupervisory Employees, Total Private, monthly | https://fred.stlouisfed.org/series/AHETPI |

The raw CSVs are downloaded with `src/fetch_data.py` and are not committed to the repo.

## Stack

- Python 3.10+
- pandas for cleaning and analysis
- SQLite for storing the monthly series and running queries
- matplotlib for charts
- Jupyter notebooks for exploration and the write-up

## Planned folder structure

```
inflation-vs-wages/
├── data/
│   └── raw/              # downloaded FRED CSVs (git-ignored)
├── notebooks/            # exploration and final analysis notebook
├── sql/
│   └── schema.sql        # SQLite table definitions
├── src/
│   ├── fetch_data.py     # downloads the FRED series as CSV
│   ├── load_db.py        # (planned) loads CSVs into SQLite
│   └── analysis.py       # (planned) computes real wages and growth rates
├── reports/              # (planned) charts and the written findings
├── requirements.txt
└── README.md
```

## Getting started

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python src/fetch_data.py
```

## Roadmap

- [x] Set up repo, folder structure, and requirements
- [x] Write a script to download CPI and wage data from FRED
- [x] Draft the SQLite schema
- [ ] Load the CSVs into SQLite
- [ ] Clean the data and align both series by month
- [ ] Compute real wages (in constant dollars) and year over year growth
- [ ] Write SQL queries for the key questions
- [ ] Make charts with matplotlib
- [ ] Write up findings in a notebook and in this README

## Findings

Coming soon. Nothing here yet because the analysis isn't done.
