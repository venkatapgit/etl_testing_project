def validate_no_nulls(df, column_name):
    null_count = df[column_name].isnull().sum()
    return null_count == 0
