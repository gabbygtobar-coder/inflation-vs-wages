-- SQLite schema for the Inflation vs. Wages project

-- One row per series per month
CREATE TABLE IF NOT EXISTS observations (
    series_id   TEXT NOT NULL,   -- e.g. 'CPIAUCSL' or 'AHETPI'
    obs_date    TEXT NOT NULL,   -- first day of the month, 'YYYY-MM-DD'
    value       REAL,            -- NULL when FRED reports a missing value
    PRIMARY KEY (series_id, obs_date)
);

-- Metadata about each series
CREATE TABLE IF NOT EXISTS series (
    series_id   TEXT PRIMARY KEY,
    title       TEXT NOT NULL,
    units       TEXT,
    source_url  TEXT
);

CREATE INDEX IF NOT EXISTS idx_observations_date ON observations (obs_date);
