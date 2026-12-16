import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # Arabic and emoji on any console
# Lesson 04: from source code to bytecode. Run: python example.py
import dis
import sys

print(f"إصدار Python عندك: {sys.version.split()[0]}\n")

# 1) Source code is just text
source = "price = 50\ntax = price * 15 / 100\nprint('الإجمالي:', price + tax)"
print("1) الكود في البداية مجرد نص:")
print("   " + source.replace("\n", "\n   "))

# 2) Compile the text into a code object (bytecode)
code = compile(source, "<lesson04>", "exec")
print(f"\n2) بعد الترجمة إلى bytecode صار حجمه {len(code.co_code)} bytes")
print(f"   الأسماء التي يستخدمها: {code.co_names}")
print(f"   الثوابت التي يحملها: {code.co_consts}")

# 3) Look at the bytecode instructions
print("\n3) أوامر الـ bytecode التي سينفذها المفسّر:")
for ins in dis.get_instructions(code):
    arg = "" if ins.argval is None else ins.argrepr
    print(f"   {ins.opname:<22} {arg}")

# 4) Run it: the interpreter executes those instructions
print("\n4) والآن التنفيذ الفعلي:")
exec(code)

# 5) Functions have bytecode too
def add(a, b):
    return a + b

count = len(list(dis.get_instructions(add)))
print(f"\n5) حتى الدالة الصغيرة add(a, b) تحتوي على {count} أوامر bytecode.")

# 6) Syntax errors are caught before anything runs
print("\n6) الخطأ في القواعد يُكتشف قبل التنفيذ:")
try:
    compile("print('hi'", "<broken>", "exec")
except SyntaxError as e:
    print(f"   SyntaxError: {e.msg} (لم يُنفذ أي سطر)")
