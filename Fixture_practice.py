import pytest


@pytest.fixture()
def setup():
    print("this is initalization of driver")
    print("starting the setup")
    yield
    print("the function is executed")
    print("End of the program")

def test_original_fun(setup):
    print("hello world")
