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

import os


def t_capture_simple():
    out = mod.run_and_capture("print(2 + 3)")
    assert out == "5", f"المتوقع '5' لكن النتيجة {out!r}"


def t_capture_is_new_process():
    out = mod.run_and_capture("import os; print(os.getpid())")
    assert out.isdigit(), f"المتوقع رقم PID لكن النتيجة {out!r}"
    assert int(out) != os.getpid(), "الكود لم يعمل في عملية جديدة"


def t_exit_zero():
    code = mod.exit_code_of("pass")
    assert code == 0, f"المتوقع 0 لكن النتيجة {code}"


def t_exit_seven():
    code = mod.exit_code_of("import sys; sys.exit(7)")
    assert code == 7, f"المتوقع 7 لكن النتيجة {code}"


print("فحص الدرس 07" + (" (الحل النموذجي)" if USE_SOLUTION else ""))
check("run_and_capture ترجع ما طبعه الكود", t_capture_simple)
check("run_and_capture تعمل في عملية جديدة", t_capture_is_new_process)
check("exit_code_of ترجع 0 عند النجاح", t_exit_zero)
check("exit_code_of ترجع رقم الخروج الصحيح", t_exit_seven)
finish()
