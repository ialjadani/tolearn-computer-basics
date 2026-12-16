import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # Arabic and emoji on any console
# Lesson 05: a tiny calculator that tokenizes, parses and evaluates. Run: python example.py

def tokenize(expr):
    tokens, number = [], ""
    for ch in expr:
        if ch.isdigit():
            number += ch          # keep building a multi-digit number
        else:
            if number:
                tokens.append(number)
                number = ""
            if ch in "+-*/()":
                tokens.append(ch)
            elif ch != " ":
                raise ValueError(f"unexpected character {ch!r}")
    if number:
        tokens.append(number)
    return tokens


def evaluate(tokens):
    # Recursive descent parser: expression -> term (+|- term)*
    pos = 0

    def peek():
        return tokens[pos] if pos < len(tokens) else None

    def take():
        nonlocal pos
        pos += 1
        return tokens[pos - 1]

    def factor():
        tok = take()
        if tok == "(":
            value = expression()
            take()  # the closing ")"
            return value
        return int(tok)

    def term():
        value = factor()
        while peek() in ("*", "/"):
            op = take()
            value = value * factor() if op == "*" else value / factor()
        return value

    def expression():
        value = term()
        while peek() in ("+", "-"):
            op = take()
            value = value + term() if op == "+" else value - term()
        return value

    return expression()


for text in ["2 + 3 * 4", "(2 + 3) * 4", "100 / 4 - 5"]:
    tokens = tokenize(text)
    print(f"النص: {text}")
    print(f"  1) Tokenizing: {tokens}")
    print(f"  2) Parsing + 3) Evaluating: النتيجة = {evaluate(tokens)}\n")

print("هذا ما يفعله المفسّر: يقرأ ويحسب فوراً.")
print("أما المترجم فيتوقف بعد Parsing ويكتب أوامر آلة في ملف ليُشغّل لاحقاً.")
