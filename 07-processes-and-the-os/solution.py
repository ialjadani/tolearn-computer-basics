"""Lesson 07 solution."""
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # Arabic and emoji on any console
import subprocess
import sys


def run_and_capture(code):
    """Run the Python `code` in a NEW process and return what it printed."""
    result = subprocess.run(
        [sys.executable, "-c", code], capture_output=True, text=True, timeout=10
    )
    return result.stdout.strip()


def exit_code_of(code):
    """Run the Python `code` in a NEW process and return its exit code."""
    result = subprocess.run(
        [sys.executable, "-c", code], capture_output=True, text=True, timeout=10
    )
    return result.returncode
