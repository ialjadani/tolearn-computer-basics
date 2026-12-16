import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # Arabic and emoji on any console
# Checks lesson 04. Run: python check.py   (or: python check.py --solution)
import dis
import sys

if "--solution" in sys.argv:
    import solution as mod
else:
    import exercise as mod


def small(a, b):
    return a + b


def bigger(items):
    total = 0
    for x in items:
        if x > 0:
            total += x
    return total


def expected_names(func):
    return [ins.opname for ins in dis.get_instructions(func)]


CHECKS = [
    ("عدد أوامر الدالة الصغيرة صحيح",
     lambda: mod.count_instructions(small) == len(expected_names(small))),
    ("الدالة الأكبر فيها أوامر أكثر",
     lambda: mod.count_instructions(bigger) > mod.count_instructions(small)),
    ("instruction_names تعيد قائمة",
     lambda: isinstance(mod.instruction_names(small), list)),
    ("أسماء الأوامر صحيحة وبالترتيب",
     lambda: mod.instruction_names(bigger) == expected_names(bigger)),
    ("آخر أمر في الدالة هو أمر رجوع (RETURN)",
     lambda: mod.instruction_names(small)[-1].startswith("RETURN")),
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
