import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # Arabic and emoji on any console
# Checks lesson 05. Run: python check.py   (or: python check.py --solution)
import sys

if "--solution" in sys.argv:
    import solution as mod
else:
    import exercise as mod

CHECKS = [
    ("tokenize('2+3')", lambda: mod.tokenize("2+3") == ["2", "+", "3"]),
    ("tokenize('12 + 3*4')", lambda: mod.tokenize("12 + 3*4") == ["12", "+", "3", "*", "4"]),
    ("الأقواس tokens", lambda: mod.tokenize("(1+20)") == ["(", "1", "+", "20", ")"]),
    ("المسافات تُتجاهل", lambda: mod.tokenize("  7   ") == ["7"]),
    ("evaluate('2 + 3 * 4') == 14", lambda: mod.evaluate("2 + 3 * 4") == 14),
    ("evaluate('(2 + 3) * 4') == 20", lambda: mod.evaluate("(2 + 3) * 4") == 20),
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
