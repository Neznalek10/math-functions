class EquationType:
    def __init__(self, sided_equation):
        self.equation = sided_equation

    def doesnt_have_variables(self):
        if self.equation["variables"]:
            return None
        if abs(self.equation["numbers"]) < 1e-12:
            return "all_x"
        return "no_solution"

    def all_exps_positive(self):
        return all(e > 0 for exps in self.equation["exponents"] for e in exps.values())

    def common_factor(self):
        if abs(self.equation["numbers"]) >= 1e-12:
            return {}
        exponents = self.equation["exponents"]
        names = {v for exps in exponents for v in exps}
        common = {v: min(exps.get(v, 0) for exps in exponents) for v in names}
        return {v: e for v, e in common.items() if e > 0}

    def is_linear(self):
        return all(len(exps) == 1 and exps[next(iter(exps))] == 1.0 for exps in self.equation["exponents"])

    


