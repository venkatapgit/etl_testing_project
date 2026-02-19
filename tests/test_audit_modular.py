from validators.schema_validator import validate_columns
from validators.null_validator import validate_no_nulls
from validators.duplicate_validator import validate_no_duplicates


def test_schema_modular(source_df):
    result = validate_columns(source_df, ["id", "name", "amount"])
    assert result["missing_columns"] == set()
    assert result["extra_columns"] == set()


def test_null_modular(source_df):
    assert validate_no_nulls(source_df, "id")


def test_duplicate_modular(source_df):
    assert validate_no_duplicates(source_df, "id")
