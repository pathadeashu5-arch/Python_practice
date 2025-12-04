import pytest

@pytest.fixture(scope="function")
def setup():
    print("initial setup")
    yield
    print("Teardown")

def test_add(setup):
    print(10+2)
