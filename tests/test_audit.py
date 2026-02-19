def test_row_count_match(source_df, target_df):
    assert len(source_df) == len(target_df)


def test_no_null_primary_key(source_df):
    assert source_df["id"].isnull().sum() == 0


def test_no_duplicates(source_df):
    assert source_df["id"].duplicated().sum() == 0
