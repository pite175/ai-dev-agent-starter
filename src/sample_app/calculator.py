from __future__ import annotations


def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def safe_divide(a: float, b: float) -> float:
    """Divide two numbers with explicit zero-division protection."""
    if b == 0:
        raise ValueError("division by zero is not allowed")
    return a / b
