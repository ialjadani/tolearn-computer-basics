"""Lesson 07 exercise. Fill the TODOs, then run: python check.py"""
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # Arabic and emoji on any console
import subprocess
import sys


def run_and_capture(code):
    """Run the Python `code` (a string) in a NEW process and return what it printed.

    Use subprocess.run with [sys.executable, "-c", code], capture_output=True,
    text=True and timeout=10. Return stdout with surrounding spaces and newlines removed.
    Example: run_and_capture("print(2 + 3)") returns "5"
    """
    # TODO
    raise NotImplementedError


def exit_code_of(code):
    """Run the Python `code` in a NEW process and return its exit code (an int).

    Example: exit_code_of("pass") returns 0
             exit_code_of("import sys; sys.exit(7)") returns 7
    """
    # TODO
    raise NotImplementedError
