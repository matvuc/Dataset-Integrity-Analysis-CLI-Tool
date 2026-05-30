def compute_dataset_score(validation, stats):
    score = 100

    # Missing values penalty
    missing_total = stats.get("missing_total", 0)
    score -= min(missing_total * 5, 30)

    # Duplicate penalty
    duplicates = stats.get("duplicate_rows", 0)
    score -= min(duplicates * 10, 30)

    # Schema penalty
    if not validation["schema"]["valid"]:
        score -= 40

    return max(score, 0)