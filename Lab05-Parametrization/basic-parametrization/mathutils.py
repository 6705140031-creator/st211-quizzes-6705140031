# Student: Min Thu Kha | Student ID: 6705140031
def is_even(number: int) -> bool:
    return number % 2 == 0


def factorial(number: int) -> int:
    if number < 0:
        raise ValueError("Factorial is not defined for negative integers")
    result = 1
    for value in range(2, number + 1):
        result *= value
    return result
