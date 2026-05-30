def validate_schema(df, required_columns):
    missing_cols = []

    for col in required_columns:
        if col not in df.columns:
            missing_cols.append(col)

    return {
        "valid": len(missing_cols) == 0,
        "missing_columns": missing_cols
    }