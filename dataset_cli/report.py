import json
import os


def generate_report(validation, stats):
    from dataset_cli.scorer import compute_dataset_score

    score = compute_dataset_score(validation, stats)

    return {
        "validation": validation,
        "stats": stats,
        "score": score
    }

def save_report_json(report, filename="output/report.json"):
    os.makedirs(os.path.dirname(filename), exist_ok=True)

    with open(filename, "w") as f:
        json.dump(report, f, indent=2)


def print_report(report):
    print("\n=== DATASET REPORT ===")
    print(json.dumps(report, indent=2))