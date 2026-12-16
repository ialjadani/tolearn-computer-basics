import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # Arabic and emoji on any console
# Checks lesson 03. Run: python check.py   (or: python check.py --solution)
import sys

if "--solution" in sys.argv:
    import solution as mod
else:
    import exercise as mod


def repeated_calls_use_cache():
    before = mod.calls
    for _ in range(5):
        mod.cached_square(9)
    return mod.calls - before == 1  # slow function ran only once


def different_numbers_are_computed():
    before = mod.calls
    mod.cached_square(2)
    mod.cached_square(3)
    return mod.calls - before == 2


CHECKS = [
    ("cached_square(4) == 16", lambda: mod.cached_square(4) == 16),
    ("cached_square(-3) == 9", lambda: mod.cached_square(-3) == 9),
    ("الرقم المكرر يُحسب مرة واحدة فقط", repeated_calls_use_cache),
    ("الأرقام المختلفة تُحسب كل واحد مرة", different_numbers_are_computed),
    ("النتائج محفوظة في cache", lambda: mod.cache.get(9) == 81),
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
