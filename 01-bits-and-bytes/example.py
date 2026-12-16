import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # Arabic and emoji on any console
# Lesson 01: bits and bytes. Run: python example.py

def show_number(n):
    # format(n, "08b") gives the 8-bit binary form
    print(f"  الرقم {n:>3} بالنظام الثنائي = {format(n, '08b')}")


print("1) الأرقام داخل الحاسب تُحفظ كـ 0 و 1 (bits):")
for n in [0, 1, 2, 5, 10, 255]:
    show_number(n)

print("\n2) byte واحد = 8 bits، إذن عدد القيم الممكنة هو 2 أس 8:")
print(f"  2 ** 8 = {2 ** 8} قيمة (من 0 إلى 255)")

print("\n3) كل حرف له رقم في Unicode:")
for ch in ["A", "a", "ب", "ع"]:
    print(f"  الحرف '{ch}' رقمه {ord(ch)}")

print("\n4) الرقم يُرمَّز إلى bytes باستخدام UTF-8:")
for word in ["Hi", "سلام", "Hi سلام"]:
    data = word.encode("utf-8")
    print(f"  '{word}': عدد الأحرف = {len(word)}، عدد الـ bytes = {len(data)}")
    print(f"     الـ bytes بالأرقام: {list(data)}")

print("\n5) لماذا يأخذ الحرف العربي 2 bytes؟")
ch = "ب"
for b in ch.encode("utf-8"):
    print(f"  {b:>3} = {format(b, '08b')}")
print("  لأن رقمه (1576) أكبر من 127، فلا يكفيه byte واحد في UTF-8.")

print("\n6) والعكس: من bytes إلى نص:")
raw = bytes([216, 168])
print(f"  {list(raw)} تُقرأ كـ '{raw.decode('utf-8')}'")
