import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # Arabic and emoji on any console
# Lesson 03 exercise. Build a tiny cache, then run: python check.py
import time

calls = 0  # counts how many times the slow function really ran


def slow_square(n):
    """A slow function. Do not change it."""
    global calls
    calls += 1
    time.sleep(0.05)
    return n * n


cache = {}


def cached_square(n):
    """Return n * n using slow_square, but remember results in cache.

    If n is already in cache, return the saved value without calling
    slow_square again.
    """
    raise NotImplementedError  # TODO
