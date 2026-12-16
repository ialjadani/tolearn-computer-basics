import sys

try:  # Arabic and emoji on any console
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

USE_SOLUTION = "--solution" in sys.argv
mod = __import__("solution" if USE_SOLUTION else "exercise")

passed = 0
failed = 0
not_done = False


def check(name, fn):
    global passed, failed, not_done
    try:
        fn()
        print("✅", name)
        passed += 1
    except NotImplementedError:
        print("⏳", name, ": لم تكتب الحل بعد")
        failed += 1
        not_done = True
    except AssertionError as e:
        print("❌", name, ":", e)
        failed += 1
    except Exception as e:  # show the error briefly, no traceback wall
        print("❌", name, ": خطأ في الكود:", type(e).__name__, e)
        failed += 1


def finish():
    print()
    if failed == 0:
        print(f"ممتاز! نجحت كل الاختبارات ({passed}).")
        sys.exit(0)
    if not_done:
        print("لم تكتب الحل بعد. افتح exercise.py وأكمل الدوال المكتوب فيها TODO.")
    print(f"نجح {passed} وفشل {failed}. راجع الملاحظات أعلاه وحاول مرة أخرى.")
    sys.exit(1)


def t_add_returns_new():
    original = [1, 2]
    result = mod.add_item(original, 3)
    assert result == [1, 2, 3], f"المتوقع [1, 2, 3] لكن النتيجة {result}"


def t_add_keeps_original():
    original = [1, 2]
    result = mod.add_item(original, 3)
    assert original == [1, 2], "القائمة الأصلية تغيّرت، يجب ألا تتغير"
    assert result is not original, "رجّعت القائمة نفسها، المطلوب قائمة جديدة"


def t_grid_equal():
    g = [[1, 2], [3, 4]]
    copy = mod.deep_copy_grid(g)
    assert copy == g, f"النسخة لا تساوي الأصل: {copy}"
    assert copy is not g, "رجّعت الكائن نفسه، المطلوب نسخة"


def t_grid_independent():
    g = [[1, 2], [3, 4]]
    copy = mod.deep_copy_grid(g)
    copy[0][0] = 99
    assert g[0][0] == 1, "تعديل النسخة غيّر الأصل: القوائم الداخلية مشتركة"


print("فحص الدرس 06" + (" (الحل النموذجي)" if USE_SOLUTION else ""))
check("add_item ترجع القائمة الصحيحة", t_add_returns_new)
check("add_item لا تغيّر القائمة الأصلية", t_add_keeps_original)
check("deep_copy_grid تنسخ القيم", t_grid_equal)
check("deep_copy_grid نسخة مستقلة تماماً", t_grid_independent)
finish()
