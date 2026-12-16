import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # Arabic and emoji on any console
# Checks lesson 02. Run: python check.py   (or: python check.py --solution)
import sys

if "--solution" in sys.argv:
    import solution as mod
else:
    import exercise as mod

SUB_ONLY = [("LOAD", "r1", 10), ("LOAD", "r2", 3), ("SUB", "r1", "r2"), ("HALT",)]
JZ_TAKEN = [("LOAD", "r1", 0), ("JZ", "r1", 3), ("LOAD", "r2", 99), ("HALT",)]
JZ_NOT_TAKEN = [("LOAD", "r1", 1), ("JZ", "r1", 3), ("LOAD", "r2", 99), ("HALT",)]
MULTIPLY = [  # 4 * 3 by repeated addition
    ("LOAD", "r1", 0), ("LOAD", "r2", 4), ("LOAD", "r3", 3), ("LOAD", "r4", 1),
    ("JZ", "r3", 8), ("ADD", "r1", "r2"), ("SUB", "r3", "r4"), ("JMP", 4),
    ("HALT",),
]

CHECKS = [
    ("SUB: 10 - 3 = 7", lambda: mod.run(SUB_ONLY)["r1"] == 7),
    ("JZ يقفز عندما القيمة صفر", lambda: mod.run(JZ_TAKEN)["r2"] == 0),
    ("JZ لا يقفز عندما القيمة ليست صفراً", lambda: mod.run(JZ_NOT_TAKEN)["r2"] == 99),
    ("برنامج كامل: 4 × 3 = 12", lambda: mod.run(MULTIPLY)["r1"] == 12),
]


def main():
    passed = 0
    for name, test in CHECKS:
        try:
            ok = test()
        except NotImplementedError:
            print("لم تكتب الحل بعد: افتح exercise.py وأكمل الدوال.")
            sys.exit(1)
        except Exception as e:  # show a short error, not a traceback
            print(f"❌ {name}: خطأ {type(e).__name__}: {e}")
            continue
        if ok:
            passed += 1
            print(f"✅ {name}")
        else:
            print(f"❌ {name}")
    print(f"\nالنتيجة: {passed} من {len(CHECKS)}")
    if passed == len(CHECKS):
        print("ممتاز! حلّك صحيح.")
    else:
        sys.exit(1)


if __name__ == "__main__":
    main()
