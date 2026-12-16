"""Lesson 08 exercise. Fill the TODOs, then run: python check.py"""
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # Arabic and emoji on any console
from pathlib import Path


def find_largest_file(folder):
    """Return the NAME (a string, like "big.txt") of the largest file in `folder`,
    searching all subfolders too. Return None if there are no files.

    Tip: Path(folder).rglob("*"), then keep only items where .is_file() is True,
    and compare .stat().st_size.
    """
    # TODO
    raise NotImplementedError


def count_by_extension(folder):
    """Return a dict mapping each file extension to how many files have it,
    searching all subfolders too. Example: {".txt": 2, ".csv": 1}
    Files with no extension use the key "" (an empty string).
    Folders are not counted.
    """
    # TODO
    raise NotImplementedError
