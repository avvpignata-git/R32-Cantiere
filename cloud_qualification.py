"""A deterministic standard-library-only function for the cloud qualification."""


def sum_of_squares(values: list[int]) -> int:
    """Return the sum of the squares of the supplied integers."""
    return sum(value * value for value in values)
