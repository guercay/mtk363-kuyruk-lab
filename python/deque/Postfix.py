# Aritmetik ifade: içek (infix) -> sonek (postfix) çevirisi ve sonek değerlendirme
# Her iki adımda da ana saklama yapısı yığındır (Python listesi: append / pop).

PREC = {"+": 1, "-": 1, "*": 2, "/": 2}


def tokens(expr):
    """'12*(3+4)' -> ['12', '*', '(', '3', '+', '4', ')']"""
    out, i = [], 0
    expr = expr.replace(" ", "").replace("×", "*").replace("−", "-")
    while i < len(expr):
        c = expr[i]
        if c.isdigit():
            j = i
            while j < len(expr) and expr[j].isdigit():
                j += 1
            out.append(expr[i:j]); i = j
            continue
        if c.isalpha() or c in "+-*/()":
            out.append(c)
        else:
            raise ValueError(f"Geçersiz simge: {c}")
        i += 1
    return out


def infix_to_postfix(expr):
    stack, output = [], []
    for t in tokens(expr):
        if t.isalnum():                       # işlenen: doğrudan çıktıya
            output.append(t)
        elif t == "(":
            stack.append(t)
        elif t == ")":                        # '(' görülene kadar boşalt
            while stack and stack[-1] != "(":
                output.append(stack.pop())
            if not stack:
                raise ValueError("Eşleşmeyen ')'")
            stack.pop()
        else:                                 # operatör
            while stack and stack[-1] != "(" and PREC[stack[-1]] >= PREC[t]:
                output.append(stack.pop())
            stack.append(t)
    while stack:
        top = stack.pop()
        if top == "(":
            raise ValueError("Eşleşmeyen '('")
        output.append(top)
    return output


def eval_postfix(post):
    stack = []
    for t in post:
        if t.isdigit():
            stack.append(float(t))
        else:
            b = stack.pop()                   # önce sağ işlenen çıkar
            a = stack.pop()
            if t == "+":   stack.append(a + b)
            elif t == "-": stack.append(a - b)
            elif t == "*": stack.append(a * b)
            else:          stack.append(a / b)
    if len(stack) != 1:
        raise ValueError("Geçersiz ifade")
    return stack[0]


if __name__ == "__main__":
    for e in ["A+B", "A+B*C", "A*(B+C)", "(A+B)*(C-D)", "A+B*(C-D/(E+F))"]:
        print(f"{e:18} -> {' '.join(infix_to_postfix(e))}")
    for e in ["2+3", "2*(3+4)", "(2+4)*7+3*(9-5)"]:
        p = infix_to_postfix(e)
        print(f"{e:18} -> {' '.join(p):22} = {eval_postfix(p):g}")
