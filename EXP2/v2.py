def print_values_above_threshold(numbers: list, threshold: int = 10) -> None:
    """Print each non-None number in the list that exceeds the threshold."""
    for number in numbers:
        if number is None:
            print("Found an empty value")
        elif number > threshold:
            print(number)


numbers = [1, 2, None, 15, 7, None, 20]
print_values_above_threshold(numbers)
