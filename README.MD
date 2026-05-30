# Dataset Integrity & Analysis CLI Tool

## Problem Statement

Machine learning and data workflows frequently fail due to poor dataset quality, including missing values, schema inconsistencies, duplicates, and corrupted data. This tool validates and analyzes datasets before they are used in downstream pipelines.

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

## Why This Project Matters

This project mirrors real-world ML/data engineering workflows where dataset integrity must be validated before training or analysis.

## What I Learned

- Building modular Python systems
- Designing CLI-based tools
- Dataset validation logic
- Structuring data pipelines
- Basic scoring heuristics for data quality
