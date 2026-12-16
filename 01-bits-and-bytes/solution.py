import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # Arabic and emoji on any console
# Lesson 01 solution.


def to_binary(n):
    """Return the binary form of a non-negative integer n as a string."""
    if n == 0:
        return "0"
    digits = []
    while n > 0:
        digits.append(str(n % 2))  # remainder is the next bit
        n //= 2
    return "".join(reversed(digits))


def count_utf8_bytes(text):
    """Return how many bytes text needs when encoded as UTF-8."""
    return len(text.encode("utf-8"))
