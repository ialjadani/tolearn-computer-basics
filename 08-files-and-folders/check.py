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

import tempfile
from pathlib import Path


def make_tree(root):
    root = Path(root)
    (root / "sub").mkdir()
    (root / "a.txt").write_text("x" * 10, encoding="utf-8")
    (root / "sub" / "big.txt").write_text("x" * 500, encoding="utf-8")
    (root / "sub" / "data.csv").write_text("x" * 50, encoding="utf-8")
    (root / "README").write_text("x", encoding="utf-8")


def t_largest():
    with tempfile.TemporaryDirectory() as tmp:
        make_tree(tmp)
        name = mod.find_largest_file(tmp)
        assert name == "big.txt", f"المتوقع 'big.txt' (داخل مجلد فرعي) لكن النتيجة {name!r}"


def t_largest_empty():
    with tempfile.TemporaryDirectory() as tmp:
        (Path(tmp) / "empty_folder").mkdir()
        name = mod.find_largest_file(tmp)
        assert name is None, f"المجلد بلا ملفات، المتوقع None لكن النتيجة {name!r}"


def t_count():
    with tempfile.TemporaryDirectory() as tmp:
        make_tree(tmp)
        counts = mod.count_by_extension(tmp)
        expected = {".txt": 2, ".csv": 1, "": 1}
        assert counts == expected, f"المتوقع {expected} لكن النتيجة {counts}"


print("فحص الدرس 08" + (" (الحل النموذجي)" if USE_SOLUTION else ""))
check("find_largest_file تجد أكبر ملف حتى في المجلدات الفرعية", t_largest)
check("find_largest_file ترجع None لمجلد بلا ملفات", t_largest_empty)
check("count_by_extension تعدّ الملفات لكل امتداد", t_count)
finish()
