"""Lesson 08 solution."""
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # Arabic and emoji on any console
from pathlib import Path


def find_largest_file(folder):
    """Return the name of the largest file in `folder` (recursive), or None."""
    files = [p for p in Path(folder).rglob("*") if p.is_file()]
    if not files:
        return None
    largest = max(files, key=lambda p: p.stat().st_size)
    return largest.name


def count_by_extension(folder):
    """Return {extension: count} for all files in `folder` (recursive)."""
    counts = {}
    for p in Path(folder).rglob("*"):
        if p.is_file():
            counts[p.suffix] = counts.get(p.suffix, 0) + 1
    return counts
