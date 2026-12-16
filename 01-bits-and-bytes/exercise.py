import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # Arabic and emoji on any console
# Lesson 01 exercise. Fill in the TODOs, then run: python check.py


def to_binary(n):
    """Return the binary form of a non-negative integer n as a string.

    Do not use bin() or format(). Examples:
        to_binary(0)  -> "0"
        to_binary(5)  -> "101"
        to_binary(10) -> "1010"
    Hint: divide by 2 repeatedly and collect the remainders.
    """
    raise NotImplementedError  # TODO


def count_utf8_bytes(text):
    """Return how many bytes text needs when encoded as UTF-8.

    Examples:
        count_utf8_bytes("Hi")   -> 2
        count_utf8_bytes("سلام") -> 8
    """
    raise NotImplementedError  # TODO
