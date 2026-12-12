import pytest
from calculator import add, subtract, divide

# 1. Basic Assertion Test
def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0

# 2. Parametrized Test (Testing multiple cases at once)
@pytest.mark.parametrize("a, b, expected", [
                            (10, 5, 5),
                            (0, 5, -5),
                            (-5, -5, 0),
                            (100, 1, 99)
                        ])
def test_subtract(a, b, expected):
    assert subtract(a, b) == expected

# 3. Floating Point Assertion
def test_divide():
    assert divide(10, 2) == 5.0
    assert divide(5, 2) == 2.5

# 4. Exception Handling Test
def test_divide_by_zero():
    with pytest.raises(ValueError) as exception_info:
        divide(10, 0)
    # Verifying the exact error message
    assert str(exception_info.value) == "Cannot divide by zero"