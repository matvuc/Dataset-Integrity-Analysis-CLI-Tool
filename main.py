import argparse
from dataset_cli.loader import load_csv
from dataset_cli.validator import run_all_validations
from dataset_cli.analyzer import get_basic_stats
from dataset_cli.report import generate_report, print_report
from dataset_cli.report import generate_report, print_report, save_report_json

def main():
    parser = argparse.ArgumentParser(description="Dataset Integrity & Analysis Tool")

    parser.add_argument("--file", required=True, help="Path to dataset CSV")

    args = parser.parse_args()

    # 1. Load dataset
    df = load_csv(args.file)

    # 2. Validate dataset
    validation_results = run_all_validations(df)

    # 3. Analyze dataset
    stats = get_basic_stats(df)

    # 4. Generate report
    report = generate_report(validation_results, stats)

    # 5. Output
    print_report(report)

    # JSON
    save_report_json(report)



if __name__ == "__main__":
    main()