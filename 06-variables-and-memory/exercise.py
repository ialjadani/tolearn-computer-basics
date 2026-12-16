"""Lesson 06 exercise. Fill the TODOs, then run: python check.py"""
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # Arabic and emoji on any console


def add_item(items, item):
    """Return a NEW list: all elements of `items` followed by `item`.

    The original `items` list must NOT change.
    Example: add_item([1, 2], 3) returns [1, 2, 3] and the input stays [1, 2].
    """
    # TODO: build a new list, do not call items.append
    raise NotImplementedError


def deep_copy_grid(grid):
    """Return a full copy of a list of lists (a grid).

    Changing any cell in the copy must NOT change the original grid.
    Do not use the copy module: build the new inner lists yourself.
    Example: deep_copy_grid([[1, 2], [3, 4]]) returns [[1, 2], [3, 4]]
    """
    # TODO: make a new list for every row
    raise NotImplementedError
