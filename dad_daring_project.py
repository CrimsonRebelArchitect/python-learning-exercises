"""
dad_daring_project.py

Simple CLI utility to analyze a number:
- compute square root (returns 0 for negative inputs)
- check parity (even/odd)
- check divisibility by 3
- print a formatted result

This module is intended for interactive use and may raise ValueError
if the user's input cannot be converted to float.
"""

import math

# Prompt the user for a number to analyze.
num = float(input("What number do you desire to know about?\n=> "))


def checking_sqrt(num: float) -> float:
    """Return the square root for non-negative numbers, otherwise 0.

    Args:
        num: The number to check.

    Returns:
        The non-negative square root if num >= 0, otherwise 0.
    """
    return 0 if num < 0 else math.sqrt(num)


def is_even(num: float) -> bool:
    """Return True if the given number is even.

    Works for integer-valued floats as well (e.g., 4.0).
    """
    return num % 2 == 0


def is_divisible_by_3(num: float) -> bool:
    """Return True if the given number is divisible by 3."""
    return num % 3 == 0


def show_results(msg: str, divider: str = "-") -> None:
    """Print a message enclosed by a divider line.

    Args:
        msg: The message to print.
        divider: Single-character string used for the border.
    """
    print(divider * len(msg))
    print(msg)
    print(divider * len(msg))


# Calculate properties of the provided number.
sqrt_check = checking_sqrt(num)
parity = is_even(num)
divisibility = is_divisible_by_3(num)

# Build the result message.
message = f"So talking about this number, {num}: "
message += (
    f'it has an {f"exact square root: ({sqrt_check}), " if sqrt_check else "imaginary square root, "}'
)
message += f'it {"is" if divisibility else "is not"} divisible by 3, '
message += f'and it is {"even" if parity else "odd"}'

# Display results to the user.
show_results(message)
