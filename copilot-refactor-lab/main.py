"""Utility functions for sorting values and calculating sums."""


def bubble_sort(numbers):
    """Return a sorted copy of a sequence using optimized bubble sort.

    Args:
        numbers: A sequence of comparable values.

    Returns:
        A new sorted list containing the values from numbers.
    """
    numbers = numbers.copy()
    end = len(numbers)

    while end > 1:
        last_swap = 0

        for i in range(end - 1):
            if numbers[i] > numbers[i + 1]:
                numbers[i], numbers[i + 1] = numbers[i + 1], numbers[i]
                last_swap = i + 1

        if last_swap == 0:
            break

        end = last_swap

    return numbers


# This function has been simplified.
def sum_of_squares(numbers):
    """Return the sum of the squares of the values in numbers.

    Args:
        numbers: An iterable of numeric values.

    Returns:
        The sum of each value multiplied by itself.
    """
    return sum(number * number for number in numbers)