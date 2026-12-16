"""Lesson 06: names point to objects. Run: python example.py"""
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # Arabic and emoji on any console


def line():
    print("-" * 40)


print("الدرس 06: المتغيرات والذاكرة")
line()

# 1. A name is bound to an object
a = [1, 2, 3]
print("أنشأنا قائمة واسمها a:", a)
print("رقم الكائن id(a):", id(a))
line()

# 2. Assignment gives a second name, it does not copy
b = a
print("كتبنا b = a")
print("id(b):", id(b))
print("هل a و b هما الكائن نفسه؟ a is b =", a is b)
b.append(4)
print("أضفنا 4 عن طريق b فقط: b.append(4)")
print("الآن a =", a, " و b =", b)
print("لاحظ: تغيّرت a أيضاً، لأنهما اسمان لكائن واحد.")
line()

# 3. A real (shallow) copy
c = a.copy()
c.append(5)
print("صنعنا نسخة: c = a.copy() ثم أضفنا 5 إلى c")
print("a =", a, " و c =", c)
print("هل a is c ؟", a is c, " (كائنان مختلفان)")
line()

# 4. Immutable objects: strings
s = "مرحبا"
old_id = id(s)
s = s + "!"
print("النصوص غير قابلة للتغيير (immutable).")
print("بعد s = s + '!' هل بقي الكائن نفسه؟", id(s) == old_id)
print("Python أنشأت نصاً جديداً وربطت الاسم s به.")
line()

# 5. The shallow copy trap with nested lists
grid = [[0, 0], [0, 0]]
shallow = grid.copy()
shallow[0][0] = 9
print("فخ النسخ السطحي: grid قائمة من قوائم")
print("نسخنا grid.copy() ثم غيّرنا shallow[0][0] = 9")
print("grid =", grid)
print("القوائم الداخلية ما زالت مشتركة، لذلك تغيّر الأصل!")
print("الحل: نسخة عميقة (deep copy) لكل قائمة داخلية. هذا هو تمرينك.")
line()

# 6. == vs is
x = [1, 2]
y = [1, 2]
print("x = [1, 2] و y = [1, 2]")
print("x == y (القيم متساوية؟):", x == y)
print("x is y (الكائن نفسه؟):", x is y)
