import pytest

@pytest.fixture(scope="function")
def function_scope():
    print("Running function fixture")
    return "function"

@pytest.fixture(scope="module")
def module_scope():
    print("Running module fixture")
    return "module"

@pytest.fixture(scope="session")
def session_scope():
    print("Running session fixture")
    return "session"

def test_scope_1(function_scope, module_scope, session_scope):
    assert True

def test_scope_2(function_scope, module_scope, session_scope):
    assert True
