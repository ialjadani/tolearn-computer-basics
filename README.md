# كيف يعمل الحاسب من الداخل

**How a computer works** · جزء من سلسلة **خلف الكواليس** من تعلّم (ToLearn)

من الكهرباء والبت إلى المعالج والذاكرة ونظام التشغيل: ماذا يحدث فعلاً داخل جهازك.

كل درس يرافق مقطعاً قصيراً (60 ثانية) على حساباتنا، وهنا تجد الكود لتجرّب بنفسك.

## ابدأ من هنا

- **[مسار التعلم](LEARNING-PATH.md)**: ترتيب الدروس، وكم تحتاج من الوقت، وكيف تذاكر كل درس.
- **[خارطة السلسلة كاملة](https://github.com/ialjadani/tolearn-computer-basics/blob/main/ROADMAP.md)**: بأي مستودع تبدأ وماذا بعده.

## الدروس

| # | الدرس | English |
|---|---|---|
| 01 | [البتات والبايتات](01-bits-and-bytes) | Bits and Bytes |
| 02 | [كيف ينفّذ المعالج الأوامر](02-cpu-fetch-decode-execute) | CPU: Fetch, Decode, Execute |
| 03 | [الذاكرة RAM مقابل القرص](03-ram-vs-disk) | RAM vs Disk |
| 04 | [ماذا يحدث عندما تضغط Run؟](04-what-happens-when-you-press-run) | What Happens When You Press Run |
| 05 | [المترجم مقابل المفسّر](05-compiled-vs-interpreted) | Compiled vs Interpreted |
| 06 | [المتغيرات والذاكرة](06-variables-and-memory) | Variables and Memory |
| 07 | [العمليات ونظام التشغيل](07-processes-and-the-os) | Processes and the OS |
| 08 | [الملفات والمجلدات](08-files-and-folders) | Files and Folders |

## كيف تستخدم الدروس

1. ثبّت Python (الإصدار 3.10 أو أحدث) من python.org. لا تحتاج أي مكتبات إضافية.
2. حمّل المستودع: زر **Code** ثم **Download ZIP**، أو:
   ```
   git clone https://github.com/ialjadani/tolearn-computer-basics.git
   ```
3. ادخل مجلد الدرس وشغّل المثال:
   ```
   cd 01-bits-and-bytes
   python example.py
   ```
4. حل التمرين في `exercise.py` ثم تحقق من حلك:
   ```
   python check.py
   ```
5. إذا علقت، الحل في `solution.py`. حاول أولاً قبل أن تفتحه.

## محتوى كل درس

| الملف | ما فيه |
|---|---|
| `README.md` | شرح الفكرة بالعربي مع مثال من الحياة اليومية |
| `example.py` | مثال جاهز للتشغيل يشرح كل خطوة |
| `exercise.py` | تمرين لتكتبه بنفسك |
| `check.py` | يفحص حلك ويخبرك إن كان صحيحاً |
| `solution.py` | الحل الكامل |

## مواد أخرى من السلسلة

- [كيف يعمل الحاسب من الداخل](https://github.com/ialjadani/tolearn-computer-basics)
- [الشبكات والإنترنت](https://github.com/ialjadani/tolearn-networking)
- [قواعد البيانات من الصفر](https://github.com/ialjadani/tolearn-databases)
- [تعلم الآلة من الصفر](https://github.com/ialjadani/tolearn-machine-learning)

## الرخصة

- الكود: رخصة MIT.
- الشرح والنصوص: رخصة CC BY 4.0 (انشره وعدّله مع ذكر المصدر).

صنعه Ibrahim Aljadani، باحث دكتوراه في الذكاء الاصطناعي، ضمن مشروع **تعلّم (ToLearn)**.
