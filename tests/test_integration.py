import os

def test_source_file_exists():
    assert os.path.exists("fixtures/sample_source.csv")
