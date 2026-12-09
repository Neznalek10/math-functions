from solver.algebra import equation_type, side_equation


class LinearEquations:
    def __init__(self, left_equation, right_equation):
        self.left_equation = left_equation
        self.right_equation = right_equation

    def linear_decisioning(self):
        sided = side_equation.OneSideEquation(parsed_left=self.left_equation, parsed_right=self.right_equation)
        sided.siding()
        equation = sided.get_sided_equation()

        eq_type = equation_type.EquationType(equation)
        state = eq_type.doesnt_have_variables()
        if state == "no_solution":
            return "no_solution"
        elif state == "all_x":
            return "all_x"
        else:
            if eq_type.is_linear():
                return equation
            else:
                return "not_linear"
