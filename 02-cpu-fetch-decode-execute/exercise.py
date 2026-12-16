import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # Arabic and emoji on any console
# Lesson 02 exercise. Add SUB and JZ to the tiny CPU, then run: python check.py


def run(program):
    """Run program on a tiny CPU and return the registers dict.

    Supported now: LOAD r value, ADD r1 r2, JMP address, HALT.
    TODO: add these two instructions:
        ("SUB", "r1", "r2")      -> r1 = r1 - r2, then go to the next line
        ("JZ", "r", address)     -> jump to address if register r == 0,
                                    otherwise go to the next line
    """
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
        elif op == "JMP":
            pc = instr[1]
        elif op == "HALT":
            return registers
        elif op in ("SUB", "JZ"):
            raise NotImplementedError  # TODO: write SUB and JZ here
        else:
            raise ValueError(f"unknown instruction {op}")
