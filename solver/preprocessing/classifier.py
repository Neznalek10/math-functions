import re


class ExpressionClassifier:
    SQUARED_VARIABLE = re.compile(r"[A-Za-z]\*\*2(?![\d.])")

    def __init__(self, formatted_expression):
        self.expression = formatted_expression

    def classify(self):
        if ">" in self.expression or "<" in self.expression:
            return "inequality"
        elif "=" in self.expression:
            return "equation"
        else:
            return "not_equation"

    def has_squared_variable(self):
        return self.SQUARED_VARIABLE.search(self.expression) is not None

    def get_variables(self):
        return {char for char in self.expression if char.isalpha()}

    #def is_quadratic_equation(self):
    #    return self.classify() == "equation" and self.has_squared_variable()
