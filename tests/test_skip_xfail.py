import sys
import pytest

@pytest.mark.skip(reason="Feature not implemented yet")
def test_future_feature():
    assert 1 == 2

@pytest.mark.skipif(
    sys.platform == "win32",
    reason="Does not run on Windows"
)
def test_linux_only_feature():
    assert True

@pytest.mark.xfail(reason="Bug #123 not fixed yet")
def test_known_bug():
    assert 1 == 2