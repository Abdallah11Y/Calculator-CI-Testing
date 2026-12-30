class Calculator:
    """Perform basic arithmetic operations."""

    def add(self, a, b):
        return a + b

    def sub(self, a, b):
        return a - b

    def mul(self, a, b):
        return a * b

    def div(self, a, b):
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return a / b

    def power(self, a, b):
        return a ** b

    def mod(self, a, b):
        if b == 0:
            raise ZeroDivisionError("Cannot calculate modulo by zero")
        return a % b
