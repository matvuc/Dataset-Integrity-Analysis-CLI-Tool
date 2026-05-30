from dataset_cli.schema import validate_schema

def check_missing_values(df):
    return df.isnull().sum().to_dict()


def check_duplicates(df):
    return int(df.duplicated().sum())


def run_all_validations(df):
    required_columns = ["id", "label", "value", "source"]

    return {
        "missing_values": check_missing_values(df),
        "duplicates": check_duplicates(df),
        "schema": validate_schema(df, required_columns)
    }