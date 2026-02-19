def validate_columns(df, expected_columns):
    actual_columns = set(df.columns)
    expected_columns = set(expected_columns)

    missing = expected_columns - actual_columns
    extra = actual_columns - expected_columns

    return {
        "missing_columns": missing,
        "extra_columns": extra,
    }
