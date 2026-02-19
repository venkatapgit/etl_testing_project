from src.transform import apply_discount

def test_apply_discount():
    assert apply_discount(100) == 90
