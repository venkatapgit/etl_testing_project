def validate_no_duplicates(df, column_name):
    duplicate_count = df[column_name].duplicated().sum()
    return duplicate_count == 0
