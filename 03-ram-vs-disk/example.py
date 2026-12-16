import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # Arabic and emoji on any console
# Lesson 03: RAM vs disk, measured live. Run: python example.py
import os
import tempfile
import time

N = 200_000
numbers = list(range(N))  # this list lives in RAM

# 1) Read from memory
start = time.perf_counter()
total_ram = 0
for _ in range(20):
    total_ram += sum(numbers)
ram_time = time.perf_counter() - start

# 2) Write the same numbers to a file on disk, then read them back each time
folder = tempfile.mkdtemp()
path = os.path.join(folder, "numbers.txt")
with open(path, "w") as f:
    f.write("\n".join(map(str, numbers)))

start = time.perf_counter()
total_disk = 0
for _ in range(20):
    with open(path) as f:  # open the file and parse it again
        total_disk += sum(int(line) for line in f)
disk_time = time.perf_counter() - start

print("قسنا الآن على جهازك جمع 200,000 رقم عشرين مرة:")
print(f"  من الذاكرة RAM: {ram_time:.4f} ثانية")
print(f"  من ملف على القرص: {disk_time:.4f} ثانية")
if ram_time > 0:
    print(f"  القراءة من الملف كانت أبطأ بحوالي {disk_time / ram_time:.0f} مرة")
print("  ملاحظة: نظام التشغيل يحتفظ بالملف في Cache بعد أول قراءة،")
print("  ومع ذلك فتح الملف وتحويل النص إلى أرقام يأخذ وقتاً إضافياً.")

# 3) A cache inside our own program
def slow_task(n):
    time.sleep(0.2)  # pretend this is slow (like reading from disk)
    return n * n

cache = {}

def fast_task(n):
    if n not in cache:
        cache[n] = slow_task(n)
    return cache[n]

print("\nفكرة Cache: نحفظ النتيجة البطيئة لنعيد استخدامها:")
for attempt in [1, 2]:
    start = time.perf_counter()
    result = fast_task(12)
    took = time.perf_counter() - start
    print(f"  المحاولة {attempt}: النتيجة {result} في {took:.3f} ثانية")
print("  المحاولة الثانية سريعة جداً لأن النتيجة كانت في الـ Cache.")

os.remove(path)
os.rmdir(folder)
