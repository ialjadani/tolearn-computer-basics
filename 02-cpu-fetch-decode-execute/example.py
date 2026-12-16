import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # Arabic and emoji on any console
# Lesson 02: a tiny CPU simulator. Run: python example.py

# Program: compute 5 + 5 + 5 by adding 5 three times with a loop counter.
PROGRAM = [
    ("LOAD", "r1", 0),      # 0: r1 = 0   (the total)
    ("LOAD", "r2", 5),      # 1: r2 = 5   (the number to add)
    ("LOAD", "r3", 3),      # 2: r3 = 3   (how many times)
    ("LOAD", "r4", -1),     # 3: r4 = -1  (to count down)
    ("ADD", "r1", "r2"),    # 4: r1 = r1 + r2
    ("ADD", "r3", "r4"),    # 5: r3 = r3 - 1
    ("JNZ", "r3", 4),       # 6: if r3 != 0 jump back to line 4
    ("HALT",),              # 7: stop
]


def run(program, verbose=True):
    registers = {"r1": 0, "r2": 0, "r3": 0, "r4": 0}
    pc = 0  # program counter: which line we are on
    steps = 0
    while True:
        instr = program[pc]          # FETCH
        op = instr[0]                # DECODE
        steps += 1
        if verbose:
            print(f"  خطوة {steps:>2} | PC={pc} | الأمر: {' '.join(map(str, instr))}")
        if op == "LOAD":             # EXECUTE
            registers[instr[1]] = instr[2]
            pc += 1
        elif op == "ADD":
            registers[instr[1]] += registers[instr[2]]
            pc += 1
        elif op == "JNZ":
            pc = instr[2] if registers[instr[1]] != 0 else pc + 1
        elif op == "HALT":
            break
        else:
            raise ValueError(f"unknown instruction {op}")
        if verbose:
            print(f"           السجلات بعد التنفيذ: {registers}")
    return registers, steps


print("معالج صغير ينفذ برنامجاً يحسب 5 + 5 + 5 بالتكرار:")
print("كل خطوة = Fetch (جلب) ثم Decode (فهم) ثم Execute (تنفيذ)\n")
regs, steps = run(PROGRAM)
print(f"\nالنتيجة في r1 = {regs['r1']}")
print(f"عدد الخطوات التي نفذها المعالج: {steps}")
print("لاحظ: سطر واحد في Python مثل total = 5 * 3 قد يحتاج عدة أوامر آلة.")
