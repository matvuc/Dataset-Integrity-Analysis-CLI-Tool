def check_missing_values(df):
    return df.isnull().sum().to_dict()


def check_duplicates(df):
    return int(df.duplicated().sum())


def run_all_validations(df):
    return {
        "missing_values": check_missing_values(df),
        "duplicates": check_duplicates(df)
    }