from greeter import greet


def test_greet_basic():
    assert greet("World") == "Hello, World!"


def test_greet_name():
    assert greet("Mohammed") == "Hello, Mohammed!"


def test_greet_empty_string():
    assert greet("") == "Hello, !"
