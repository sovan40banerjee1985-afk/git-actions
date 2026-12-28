from calculator import add, get_app_env, subtract


def test_api_key_env():
    assert get_app_env() is not None

def test_add():
    assert add(10,20) == 30

def test_subtract():
    assert subtract(20,10) == 10

def test_app_env():
    assert get_app_env() == "testing"