# Student: Min Thu Kha | Student ID: 6705140031
def add(first: float, second: float) -> float:
    return first + second


def subtract(first: float, second: float) -> float:
    return first - second


def multiply(first: float, second: float) -> float:
    return first * second


def divide(first: float, second: float) -> float:
    if second == 0:
        raise ValueError("The divisor must not be zero")
    return first / second
