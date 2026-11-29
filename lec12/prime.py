"""Practice documenting a prime checker with docstrings and type hints."""

import math


def is_prime(number: int) -> bool:
    """Check whether an integer is prime.

    Args:
        number (int): The integer to check.

    Returns:
        bool: True if number is prime, False otherwise. Integers less
        than 2 are not prime.
    """
    if number < 2:
        return False

    # Factors occur in pairs, so checking through the square root is enough.
    for divisor in range(2, int(math.sqrt(number)) + 1):
        if number % divisor == 0:
            return False

    return True


if __name__ == "__main__":
    for candidate in (-1, 0, 1, 2, 3, 4, 9, 17, 25):
        print(f"is_prime({candidate}) = {is_prime(candidate)}")

    # To observe IDE type warnings, uncomment this call without running it:
    # is_prime("hello")
