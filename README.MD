# Dataset Integrity & Analysis CLI Tool

## Problem Statement

Data workflows — whether in machine learning, business intelligence, or exploratory analysis — frequently fail due to poor dataset quality: missing values, schema inconsistencies, duplicates, and corrupted data. This tool validates and analyzes datasets before they are used in any downstream process, from model training to dashboards to ad-hoc reporting.

## What This Project Does

- Validates dataset schema integrity
- Detects missing values and duplicates
- Computes dataset quality statistics
- Generates a dataset quality score (0–100)
- Outputs structured JSON reports for downstream use

## Architecture

```
CSV Input
   ↓
Loader
   ↓
Validator (missing values, duplicates)
   ↓
Schema Checker
   ↓
Analyzer (stats)
   ↓
Scorer (0–100 quality score)
   ↓
Report Generator
   ↓
CLI Output + JSON Export
```

## Tech Stack

- Python
- Pandas
- NumPy
- CLI (argparse)
- JSON reporting

## Features

- Dataset schema validation
- Missing value detection
- Duplicate row detection
- Statistical analysis of dataset
- Dataset quality scoring system
- JSON export for machine-readable output

## Usage

```bash
python main.py --file examples/sample_dataset.csv
```

## Example Output

```json
{
  "validation": {
    "missing_values": {},
    "duplicates": 1,
    "schema": {
      "valid": true
    }
  },
  "stats": {
    "rows": 10,
    "columns": 4
  },
  "score": 85
}
```

## Use Cases

- **Data analysts** — quickly audit a CSV before building reports or visualisations to catch missing values or type mismatches early
- **ML / data engineers** — validate datasets before feeding them into training pipelines or feature stores
- **Business intelligence** — sanity-check exported data from warehouses (Snowflake, BigQuery, etc.) before loading into BI tools
- **Ad-hoc exploration** — get a fast statistical overview of any unfamiliar dataset without writing throwaway scripts

## Why This Project Matters

Poor data quality is a universal problem across roles. A data analyst wasting time debugging a broken pivot table and an ML engineer chasing a silent training failure are dealing with the same root cause — unvalidated input data. This tool gives any data practitioner a fast, structured way to assess dataset health before investing further work.

## What I Learned

- Building modular Python systems
- Designing CLI-based tools
- Dataset validation logic
- Structuring data pipelines
- Basic scoring heuristics for data quality
