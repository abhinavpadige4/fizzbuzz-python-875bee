"""
FizzBuzz in Python.

For each integer from 1 to n:
  - divisible by 3 and 5 -> "FizzBuzz"
  - divisible by 3        -> "Fizz"
  - divisible by 5        -> "Buzz"
  - otherwise             -> the number as a string

The module also contains assert-based tests (run with `python fizzbuzz.py`).
"""

from typing import List


def fizzbuzz(n: int) -> List[str]:
    """Return the FizzBuzz sequence for the integers 1..n (inclusive)."""
    if n < 1:
        raise ValueError("n must be >= 1")

    result: List[str] = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            result.append("FizzBuzz")
        elif i % 3 == 0:
            result.append("Fizz")
        elif i % 5 == 0:
            result.append("Buzz")
        else:
            result.append(str(i))
    return result


def _run_tests() -> None:
    """Assert-based tests for fizzbuzz()."""
    # First 15 values are the canonical FizzBuzz pattern.
    expected_first_15 = [
        "1", "2", "Fizz", "4", "Buzz",
        "Fizz", "7", "8", "Fizz", "Buzz",
        "11", "Fizz", "13", "14", "FizzBuzz",
    ]
    assert fizzbuzz(15) == expected_first_15, "First 15 values mismatch"

    # Single-element edge cases.
    assert fizzbuzz(1) == ["1"]
    assert fizzbuzz(3) == ["1", "2", "Fizz"]
    assert fizzbuzz(5) == ["1", "2", "Fizz", "4", "Buzz"]

    # Multiples of 15 produce "FizzBuzz".
    assert fizzbuzz(15)[-1] == "FizzBuzz"
    assert fizzbuzz(30)[-1] == "FizzBuzz"

    # Length of the sequence equals n.
    assert len(fizzbuzz(100)) == 100

    # Invalid input raises.
    try:
        fizzbuzz(0)
        raise AssertionError("fizzbuzz(0) should have raised ValueError")
    except ValueError:
        pass

    print("All FizzBuzz tests passed.")


if __name__ == "__main__":
    _run_tests()
    print(fizzbuzz(15))
