import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # Arabic and emoji on any console
# Lesson 04 solution.
import dis


def count_instructions(func):
    """Return how many bytecode instructions func has."""
    return sum(1 for _ in dis.get_instructions(func))


def instruction_names(func):
    """Return a list of the instruction names (opname) of func, in order."""
    return [ins.opname for ins in dis.get_instructions(func)]
