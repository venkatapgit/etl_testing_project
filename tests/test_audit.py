def test_row_count_match(source_df, target_df):
    assert len(source_df) == len(target_df)


def test_no_null_primary_key(source_df):
    assert source_df["id"].isnull().sum() == 0

#auditing is the process of reviewing and verifying the data to ensure its accuracy, completeness, and consistency. It involves checking for errors, inconsistencies, and anomalies in the data to maintain data integrity and reliability. Auditing can be performed manually or through automated tools, and it is essential for making informed decisions based on trustworthy data.
def test_no_duplicates(source_df):
    assert source_df["id"].duplicated().sum() == 0
