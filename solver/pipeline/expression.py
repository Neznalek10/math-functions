from solver.pipeline import linear_equations
from solver.preprocessing import formatter, classifier
from solver.parsing import equation_parser


class Expression:
    def __init__(self, raw_expression):
        self.expression = raw_expression

    def expression_format(self):
        return formatter.ExpressionFormatter(self.expression).normalize()

    def expression_clasification(self):
        formatted = self.expression_format()
        kind = classifier.ExpressionClassifier(formatted).classify()

        if kind == "inequality":
            raise ValueError("Doesn't support inequality yet.")
        if kind != "equation":
            raise ValueError("Non expressions not supported yet.")

        parser = equation_parser.EquationParser(formatted)
        left, right = parser.split_sides()
        parsed_left = parser.parse_side(left)
        parsed_right = parser.parse_side(right)
        result = linear_equations.LinearEquations(left_equation=parsed_left, right_equation=parsed_right).linear_decisioning()

        if result == "no_solution":
            raise ValueError("The equation doesn't have an answer.")
        if result == "not_linear":
            raise ValueError("Non-linear equations not supported yet.")
        if result == "all_x":
            print("For all variables -> everything is correct.")
        return result
