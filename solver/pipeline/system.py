from solver.pipeline import expression
from solver.methods import gauss


class ExpressionLooping:
    def __init__(self, user_input):
        self.expressions = user_input
        self.values = {}

    def expressions_looping(self):
        for n, expr in enumerate(self.expressions.split(";")):
            result = expression.Expression(expr).expression_clasification()
            self.values[n] = result

    def gauss_structuring(self):
        gauss_format = [[],[]] # = [(n)[coefs]], [nums]]
        var_stack = sorted({var for eq in self.values.values() if isinstance(eq, dict) for var in eq["variables"]})
        for eq in self.values.values():
            if not isinstance(eq, dict): # Filters messages or strings.
                continue
            row = [0.0] * len(var_stack)
            for var, coef in zip(eq["variables"], eq["coeficients"]):
                row[var_stack.index(var)] = coef
            gauss_format[0].append(row)
            gauss_format[1].append(eq["numbers"])

        if len(gauss_format[0]) != len(var_stack):
            raise ValueError("The equation is unsolvable -> the number of variables and the number of equations does not match!")
        return gauss_format
    
    def linear_result(self):
        print(gauss.gauss(*self.gauss_structuring()))
