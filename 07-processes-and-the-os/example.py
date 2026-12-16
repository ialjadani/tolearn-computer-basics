"""Lesson 07: processes, PIDs, child processes and threads. Run: python example.py"""
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # Arabic and emoji on any console
import os
import subprocess
import sys
import threading


def line():
    print("-" * 40)


print("الدرس 07: العمليات ونظام التشغيل")
line()

# 1. Our own process
print("هذه العملية لها رقم من نظام التشغيل (PID):", os.getpid())
print("ورقم العملية الأم التي شغّلتها (Parent PID):", os.getppid())
line()

# 2. Start a child process
child_code = "import os; print(os.getpid(), os.getppid())"
result = subprocess.run(
    [sys.executable, "-c", child_code], capture_output=True, text=True, timeout=10
)
child_pid, child_parent = result.stdout.split()
print("شغّلنا عملية ابنة (child process) تشغّل Python أيضاً.")
print("رقم العملية الابنة:", child_pid)
print("رقم أبيها كما تراه هي:", child_parent, " (هو رقمنا نحن:", os.getpid(), ")")
print("رقم الخروج (exit code):", result.returncode, " والصفر يعني نجاح")
line()

# 3. Separate memory: the child cannot see our variables
secret = "قيمة موجودة في ذاكرة الأب فقط"
probe = subprocess.run(
    [sys.executable, "-c", "print('secret' in dir())"],
    capture_output=True, text=True, timeout=10,
)
print("عرّفنا متغيراً اسمه secret في عمليتنا.")
print("هل تراه العملية الابنة؟", probe.stdout.strip())
print("لا، لأن كل عملية لها ذاكرة خاصة بها.")
line()

# 4. Threads share memory
results = []


def worker(n):
    results.append(n * n)  # all threads write to the same list


threads = [threading.Thread(target=worker, args=(i,)) for i in range(1, 5)]
for t in threads:
    t.start()
for t in threads:
    t.join()
print("شغّلنا 4 خيوط (threads) داخل العملية نفسها، وكل خيط أضاف مربع رقمه.")
print("القائمة المشتركة بعد انتهائها:", sorted(results))
print("الخيوط تتشارك الذاكرة نفسها، لذلك رأت كلها القائمة نفسها.")
line()

# 5. Exit codes
bad = subprocess.run([sys.executable, "-c", "import sys; sys.exit(3)"], timeout=10)
print("عملية أنهت نفسها بـ sys.exit(3)، ورقم خروجها:", bad.returncode)
print("أي رقم غير الصفر يعني أن شيئاً لم يسر كما يجب.")
