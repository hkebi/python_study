import pytest

from main import add, fibonacci, greet


def test_greet():
    assert greet("World") == "Hello, World! Welcome to Python Study."
    assert greet("Python") == "Hello, Python! Welcome to Python Study."


def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(0.1, 0.2) == pytest.approx(0.3)


def test_fibonacci_empty():
    assert fibonacci(0) == []
    assert fibonacci(-1) == []


def test_fibonacci_single():
    assert fibonacci(1) == [0]


def test_fibonacci_sequence():
    assert fibonacci(5) == [0, 1, 1, 2, 3]
    assert fibonacci(10) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
