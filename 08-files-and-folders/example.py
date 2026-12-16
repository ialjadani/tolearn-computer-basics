"""Lesson 08: file systems and paths with pathlib. Run: python example.py"""
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # Arabic and emoji on any console
import tempfile
from pathlib import Path


def line():
    print("-" * 40)


print("الدرس 08: الملفات والمجلدات")
line()

print("المجلد الحالي (current folder):", Path.cwd())
print("مسار هذا الملف المطلق (absolute path):", Path(__file__).resolve())
line()

# Work inside a temporary folder so we never touch the user's files
with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    print("أنشأنا مجلداً مؤقتاً:", root)

    notes = root / "notes"
    notes.mkdir()
    (notes / "hello.txt").write_text("Hello", encoding="utf-8")
    (notes / "arabic.txt").write_text("مرحبا", encoding="utf-8")
    (root / "data.csv").write_text("name,score\nSara,90\n", encoding="utf-8")
    print("كتبنا 3 ملفات، اثنان منها داخل مجلد فرعي اسمه notes.")
    line()

    print("محتوى المجلد الرئيسي فقط (iterdir):")
    for item in sorted(root.iterdir()):
        kind = "مجلد" if item.is_dir() else "ملف"
        print("  ", kind, ":", item.name)
    line()

    print("كل الملفات مع المجلدات الفرعية (rglob) وأحجامها:")
    for f in sorted(root.rglob("*")):
        if f.is_file():
            print("  ", f.relative_to(root), ":", f.stat().st_size, "بايت")
    print("لاحظ: 'Hello' خمسة حروف إنجليزية = 5 بايت،")
    print("و'مرحبا' خمسة حروف عربية = 10 بايت، لأن الحرف العربي بايتان في UTF-8.")
    line()

    p = notes / "arabic.txt"
    print("أجزاء المسار:")
    print("   الاسم name:", p.name)
    print("   بدون امتداد stem:", p.stem)
    print("   الامتداد suffix:", p.suffix)
    print("   المجلد الأب parent:", p.parent.name)
    print("   القراءة:", p.read_text(encoding="utf-8"))
    line()

print("خرجنا من with فحُذف المجلد المؤقت تلقائياً. هل ما زال موجوداً؟", root.exists())
