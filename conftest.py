import pytest
import pandas as pd

@pytest.fixture
def source_df():
    return pd.read_csv("fixtures/sample_source.csv")

@pytest.fixture
def target_df():
    return pd.read_csv("fixtures/sample_target.csv")

@pytest.fixture
def environment():
    return {"env": "test"}

@pytest.fixture
def base_number():
    return 10

@pytest.fixture
def doubled_number(base_number):
    return base_number * 2
#fixtures are to save the reused codes