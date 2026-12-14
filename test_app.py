from app import add, subtract, multiply, divide

import pytest


def test_add():
    assert add(10, 5) == 15


def test_subtract():
    assert subtract(10, 5) == 5


def test_multiply():
    assert multiply(10, 5) == 50


def test_divide():
    assert divide(10, 5) == 2


def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(10, 0)
```[cite: 1]

Quick note: unlike the earlier snippet, this version expects `divide(10, 0)` to raise `ValueError` rather than `ZeroDivisionError`[cite: 1].
