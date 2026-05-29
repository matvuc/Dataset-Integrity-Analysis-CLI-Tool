import json


def generate_report(validation, stats):
    return {
        "validation": validation,
        "stats": stats
    }


def print_report(report):
    print("\n=== DATASET REPORT ===")
    print(json.dumps(report, indent=2))