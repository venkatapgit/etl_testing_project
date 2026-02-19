import pytest

def multiply(a, b):
    return a * b

@pytest.mark.parametrize(
    "a,b,expected",
    [
        (2, 3, 6),
        (5, 5, 25),
        (10, 0, 0),
    ],
)
def test_multiply(a, b, expected):
    assert multiply(a, b) == expected
