"""Utility functions for sorting and numeric calculations."""


def bubble_sort(values):
    """Return a new list containing values in ascending order.

    Args:
        values: A sequence of mutually comparable values.

    Returns:
        A new list containing the values sorted in ascending order.
    """
    result = values.copy()
    end = len(result)

    while end > 1:
        last_swap = 0

        for index in range(end - 1):
            if result[index] > result[index + 1]:
                result[index], result[index + 1] = (
                    result[index + 1],
                    result[index],
                )
                last_swap = index + 1

        if last_swap == 0:
            break

        # Elements after the last swap are already in their final position.
        end = last_swap

    return result


def sum_of_squares(numbers):
    """Return the sum of the squares of the given numbers.

    Args:
        numbers: An iterable of numbers.

    Returns:
        The sum of each number multiplied by itself.
    """
    return sum(number * number for number in numbers)