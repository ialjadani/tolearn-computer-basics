import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # Arabic and emoji on any console
# Lesson 05 exercise. Write the tokenizer, then run: python check.py


def tokenize(expr):
    """Split a math expression into tokens and return them as a list of strings.

    - Numbers can have several digits: "12" is one token.
    - The operators + - * / and the brackets ( ) are tokens.
    - Spaces are ignored.
    Example:
        tokenize("12 + 3*4") -> ["12", "+", "3", "*", "4"]
    """
    raise NotImplementedError  # TODO


def evaluate(expr):
    """Ready for you: computes + - * / with correct order, using your tokenize()."""
    tokens = tokenize(expr)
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
            take()
            return value
        return int(tok)

    def term():
        value = factor()
        while peek() in ("*", "/"):
            value = value * factor() if take() == "*" else value / factor()
        return value

    def expression():
        value = term()
        while peek() in ("+", "-"):
            value = value + term() if take() == "+" else value - term()
        return value

    return expression()
