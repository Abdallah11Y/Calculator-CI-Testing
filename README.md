# Calculator CI Testing

[![Calculator CI](https://github.com/Abdallah11Y/Calculator-CI-Testing/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/Abdallah11Y/Calculator-CI-Testing/actions/workflows/ci.yml)

A simple Python object-oriented calculator demonstrating Git feature branches, pull requests, unit testing, and continuous integration.

## Operations

| Method | Description | Example |
| --- | --- | --- |
| add(a, b) | Addition | add(2, 3) = 5 |
| sub(a, b) | Subtraction | sub(8, 3) = 5 |
| mul(a, b) | Multiplication | mul(4, 3) = 12 |
| div(a, b) | Division | div(12, 3) = 4.0 |
| power(a, b) | Exponentiation | power(2, 3) = 8 |
| mod(a, b) | Modulo | mod(10, 3) = 1 |

Division and modulo by zero raise ZeroDivisionError.

## Usage

```python
from calculator import Calculator

calc = Calculator()
print(calc.add(2, 3))
print(calc.div(12, 3))
```

## Running tests

Requires Python 3.12 for the CI environment. No third-party dependencies.

```bash
python -m unittest discover -v
```

The suite contains 26 tests: one smoke test, eight addition/subtraction tests, nine multiplication/division tests, and eight power/modulo tests.

## Git workflow

- main: integrated code
- feature/ci-setup: Calculator skeleton, smoke test and CI
- feature/add-subtract: addition, subtraction and tests
- feature/multiply-divide: multiplication, division and tests
- feature/power-modulo: power, modulo, tests and documentation

Each feature has its own commits and pull request.

## Continuous integration

GitHub Actions checks out the repository, sets up Python 3.12, and runs all unit tests on pushes, pull requests targeting main, or manual dispatch. A failed test fails the CI job.
