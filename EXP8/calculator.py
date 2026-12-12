class Calculator:
    """A simple calculator class.

    Provides basic arithmetic operations.
    """

    def add(self, a, b):
        """Return the sum of two numbers.

        :param a: First number
        :param b: Second number
        :return: Sum of a and b
        """
        return a + b

    def divide(self, a, b):
        """Return the quotient of two numbers.

        :param a: Numerator
        :param b: Denominator
        :raises ZeroDivisionError: If b is 0
        :return: Result of a / b
        """
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return a / b