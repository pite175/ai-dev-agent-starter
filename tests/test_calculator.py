from __future__ import annotations

import pytest

from src.sample_app.calculator import add, multiply, safe_divide, subtract


def test_add() -> None:
    assert add(1, 2) == 3


def test_subtract() -> None:
    assert subtract(5, 3) == 2


def test_multiply() -> None:
    assert multiply(4, 3) == 12


def test_safe_divide() -> None:
    assert safe_divide(10, 2) == 5


def test_safe_divide_zero() -> None:
    with pytest.raises(ValueError, match="division by zero"):
        safe_divide(10, 0)
