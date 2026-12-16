"""Lesson 06 solution."""
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # Arabic and emoji on any console


def add_item(items, item):
    """Return a NEW list: all elements of `items` followed by `item`."""
    return items + [item]  # `+` builds a new list object


def deep_copy_grid(grid):
    """Return a full copy of a list of lists (a grid)."""
    return [list(row) for row in grid]  # a new list for every row
