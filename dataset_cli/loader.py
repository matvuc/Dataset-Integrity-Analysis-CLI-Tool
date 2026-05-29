"""
1. Read CSV using pandas
2. Validate file exists
3. Return the dataframe
"""

import pandas as pd
import os


def load_csv(file_path: str):
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    try:
        df = pd.read_csv(file_path)
        return df
    except Exception as e:
        raise ValueError(f"Failed to load CSV: {e}")