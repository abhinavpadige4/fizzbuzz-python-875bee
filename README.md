# FizzBuzz in Python

A clean FizzBuzz implementation with assert-based tests.

## Problem

For each integer from 1 to `n`:

- Divisible by both 3 and 5 → `"FizzBuzz"`
- Divisible by 3 → `"Fizz"`
- Divisible by 5 → `"Buzz"`
- Otherwise → the number as a string

## Usage

```bash
python fizzbuzz.py
```

Running the file executes the assert-based tests and prints the first 15 values.

## Function

```python
fizzbuzz(n: int) -> List[str]
```

Returns the FizzBuzz sequence for integers `1..n` (inclusive). Raises `ValueError` if `n < 1`.

## Complexity

- **Time:** O(n) — one pass over the range.
- **Space:** O(n) — the output list.
