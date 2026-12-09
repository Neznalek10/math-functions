import re

# ---- Replacing commonly used other operations so the computer understands ----

def func_format(user_input):
    user_input = user_input.replace(" ", "")
    user_input = user_input.replace(":", "/")
    user_input = user_input.replace("^", "**")
    user_input = user_input.replace(",", ".")
    return user_input


#---------------- splitting right and left side --------------

def func_sides(formated):
    left, right = formated.split("=")
    return left, right


#------------------ counting and collecting info from sides ----------------------

TOKEN = re.compile(r"\d+\.?\d*|\.\d+|[A-Za-z]|\*\*|[*/+-]")


def var_key(exps):
    """Builds a canonical name: x, x*y, x**2, /x, x/y."""
    def one(v, e):
        return v if e == 1 else f"{v}**{e:g}"

    up = [one(v, e) for v, e in sorted(exps.items()) if e > 0]
    down = [one(v, -e) for v, e in sorted(exps.items()) if e < 0]
    return "*".join(up) + "".join("/" + d for d in down)


def split_blocks(side):
    """Splits on + and - that separate terms, not on signs after * / ** or inside a block."""
    blocks, sign, start = [], 1, 0
    i = 0
    while i < len(side):
        c = side[i]
        if c in "+-" and (i == start or side[i - 1] not in "*/"):
            if i > start:
                blocks.append((sign, side[start:i]))
                sign, start = 1, i
            while i < len(side) and side[i] in "+-":
                if side[i] == "-":
                    sign = -sign
                i += 1
            start = i
            continue
        i += 1
    if start < len(side):
        blocks.append((sign, side[start:]))
    return blocks


def parse_block(text):
    """Returns (coef, {var: exponent}). Evaluates left to right, implicit multiplication allowed.
    A number divides the coefficient, a variable divides by lowering its exponent."""
    tokens = TOKEN.findall(text)
    coef, exps = 1.0, {}
    op, i = "*", 0

    def signed_number():
        nonlocal i
        sign = 1
        while tokens[i] in "+-":
            sign *= -1 if tokens[i] == "-" else 1
            i += 1
        value = float(tokens[i]) * sign
        i += 1
        return value

    while i < len(tokens):
        sign = 1
        while tokens[i] in "+-":
            sign *= -1 if tokens[i] == "-" else 1
            i += 1
        atom = tokens[i]
        i += 1
        power = 1.0
        if i < len(tokens) and tokens[i] == "**":
            i += 1
            power = signed_number()

        if atom.isalpha():
            exps[atom] = exps.get(atom, 0) + (power if op == "*" else -power)
            coef *= sign
        else:
            value = float(atom) ** power * sign
            coef = coef * value if op == "*" else coef / value

        op = "*"
        if i < len(tokens) and tokens[i] in ("*", "/"):
            op = tokens[i]
            i += 1

    return coef, {v: e for v, e in exps.items() if e != 0}


def func_data(side):
    """Takes one formatted side and returns, per +/- block, its coefficient and variables.
    Like terms are merged. Blocks without variables go to numbers."""
    terms = {}
    numbers = []

    for sign, block in split_blocks(side):
        coef, exps = parse_block(block)
        coef *= sign
        if exps:
            key = var_key(exps)
            terms[key] = terms.get(key, 0.0) + coef
        else:
            numbers.append(coef)

    return {
        "coeficients": list(terms.values()),
        "variables": list(terms.keys()),
        "numbers": numbers,
    }
