import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # Arabic and emoji on any console
# Lesson 04 exercise. Use the dis module, then run: python check.py
import dis


def count_instructions(func):
    """Return how many bytecode instructions func has.

    Hint: dis.get_instructions(func) gives the instructions one by one.
    """
    raise NotImplementedError  # TODO


def instruction_names(func):
    """Return a list of the instruction names (opname) of func, in order.

    Example result (depends on your Python version):
        ['RESUME', 'LOAD_FAST', 'LOAD_FAST', 'BINARY_OP', 'RETURN_VALUE']
    """
    raise NotImplementedError  # TODO
