from calculator import add , subtract , get_app_env

def test_add():
    assert add(10,20) == 30

def test_subtract():
    assert subtract(20,10) == 10

def test_app_env():
    assert get_app_env() == "testing"