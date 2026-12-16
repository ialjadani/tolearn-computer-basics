import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # Arabic and emoji on any console
# Lesson 02 solution.


def run(program):
    """Run program on a tiny CPU and return the registers dict."""
    registers = {"r1": 0, "r2": 0, "r3": 0, "r4": 0}
    pc = 0
    while True:
        instr = program[pc]
        op = instr[0]
        if op == "LOAD":
            registers[instr[1]] = instr[2]
            pc += 1
        elif op == "ADD":
            registers[instr[1]] += registers[instr[2]]
            pc += 1
        elif op == "SUB":
            registers[instr[1]] -= registers[instr[2]]
            pc += 1
        elif op == "JMP":
            pc = instr[1]
        elif op == "JZ":
            pc = instr[2] if registers[instr[1]] == 0 else pc + 1
        elif op == "HALT":
            return registers
        else:
            raise ValueError(f"unknown instruction {op}")
