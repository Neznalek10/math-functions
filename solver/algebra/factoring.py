from solver.parsing.equation_parser import EquationParser


class Factoring:
    def __init__(self, sided_equation, factor):
        self.equation = sided_equation
        self.factor = factor

    def factoring(self):
        if abs(self.equation["numbers"]) >= 1e-12:
            raise ValueError("can only factor an equation whose right side is 0")

        variables, coeficients, exponents = [], [], []
        numbers = 0.0

        for coef, exps in zip(self.equation["coeficients"], self.equation["exponents"]):
            reduced = dict(exps)
            for var, power in self.factor.items():
                if reduced.get(var, 0) < power:
                    raise ValueError("factor does not divide every term")
                reduced[var] -= power
                if reduced[var] == 0:
                    del reduced[var]

            if reduced:
                variables.append(EquationParser._var_key(reduced))
                coeficients.append(coef)
                exponents.append(reduced)
            else:
                numbers -= coef

        return {
            "factor": dict(self.factor),
            "rest": {
                "numbers": numbers,
                "variables": variables,
                "coeficients": coeficients,
                "exponents": exponents,
            },
        }

    def as_text(self):
        result = self.factoring()
        rest = result["rest"]
        parts = [f"{c:+g}*{v}" for c, v in zip(rest["coeficients"], rest["variables"])]
        if rest["numbers"]:
            parts.append(f"{-rest['numbers']:+g}")
        factor = "*".join(v if p == 1 else f"{v}**{p:g}" for v, p in result["factor"].items())
        return f"{factor} * ({' '.join(parts)}) = 0"
