import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # Arabic and emoji on any console
# Checks lesson 01. Run: python check.py   (or: python check.py --solution)
import sys

if "--solution" in sys.argv:
    import solution as mod
else:
    import exercise as mod

CHECKS = [
    ("to_binary(0) == '0'", lambda: mod.to_binary(0) == "0"),
    ("to_binary(5) == '101'", lambda: mod.to_binary(5) == "101"),
    ("to_binary(255) == '11111111'", lambda: mod.to_binary(255) == "11111111"),
    ("to_binary(1024)", lambda: mod.to_binary(1024) == bin(1024)[2:]),
    ("count_utf8_bytes('Hi') == 2", lambda: mod.count_utf8_bytes("Hi") == 2),
    ("count_utf8_bytes('سلام') == 8", lambda: mod.count_utf8_bytes("سلام") == 8),
    ("count_utf8_bytes('') == 0", lambda: mod.count_utf8_bytes("") == 0),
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
