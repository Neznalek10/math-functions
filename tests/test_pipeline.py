import contextlib
import io
import unittest

from solver.algebra.equation_type import EquationType
from solver.algebra.factoring import Factoring
from solver.algebra.side_equation import OneSideEquation
from solver.methods.gauss import gauss
from solver.parsing.equation_parser import EquationParser
from solver.pipeline.system import ExpressionLooping
from solver.preprocessing.classifier import ExpressionClassifier
from solver.preprocessing.formatter import ExpressionFormatter


def solve(text):
    looping = ExpressionLooping(text)
    with contextlib.redirect_stdout(io.StringIO()):
        looping.expressions_looping()
    return gauss(*looping.gauss_structuring())


def sided(text):
    parser = EquationParser(ExpressionFormatter(text).normalize())
    left, right = parser.split_sides()
    one_side = OneSideEquation(parser.parse_side(left), parser.parse_side(right))
    one_side.siding()
    return one_side.get_sided_equation()


class FormatterAndClassifier(unittest.TestCase):
    def test_normalize(self):
        self.assertEqual(ExpressionFormatter("2x^2 : 4, 5 = 1").normalize(), "2x**2/4.5=1")

    def test_classify(self):
        self.assertEqual(ExpressionClassifier("x+1=2").classify(), "equation")
        self.assertEqual(ExpressionClassifier("x+1>=2").classify(), "inequality")
        self.assertEqual(ExpressionClassifier("x+1").classify(), "not_equation")


class Parser(unittest.TestCase):
    def test_merges_like_terms_and_divides_by_numbers(self):
        parsed = EquationParser("").parse_side("6x/3-x/2+4")
        self.assertEqual(parsed["variables"], ["x"])
        self.assertEqual(parsed["coeficients"], [1.5])
        self.assertEqual(parsed["numbers"], [4.0])

    def test_exponents_and_division_by_variable(self):
        parsed = EquationParser("").parse_side("x*y+2x/y")
        self.assertEqual(parsed["exponents"], [{"x": 1.0, "y": 1.0}, {"x": 1.0, "y": -1.0}])


class SideAndType(unittest.TestCase):
    def test_cancelled_terms_make_it_linear(self):
        equation = sided("x**2+x=x**2-3")
        self.assertTrue(EquationType(equation).is_linear())
        self.assertEqual(equation["numbers"], -3.0)

    def test_no_variables_left(self):
        self.assertEqual(EquationType(sided("x-x=1")).doesnt_have_variables(), "no_solution")
        self.assertEqual(EquationType(sided("x=x")).doesnt_have_variables(), "all_x")

    def test_common_factor_and_factoring(self):
        equation = sided("x*y+y**2-y=0")
        factor = EquationType(equation).common_factor()
        self.assertEqual(factor, {"y": 1.0})
        rest = Factoring(equation, factor).factoring()["rest"]
        self.assertEqual(rest["numbers"], 1.0)
        self.assertTrue(EquationType(rest).is_linear())


class Solving(unittest.TestCase):
    def test_two_equations(self):
        self.assertEqual(solve("2x + y = 5; x - y = 1"), [2.0, 1.0])

    def test_three_equations(self):
        self.assertEqual([round(v, 9) for v in solve("x+y+z=6; 2y+5z=-4; 2x+5y-z=27")], [5.0, 3.0, -2.0])

    def test_single_equation(self):
        self.assertEqual(solve("x + 3 = 2x - 4"), [7.0])

    def test_always_true_equation_is_skipped(self):
        self.assertEqual([round(v, 9) for v in solve("x + y = 3; y = 1; z = z; z + x = 2")], [2.0, 1.0, 0.0])

    def test_unsupported_or_unsolvable_input_raises(self):
        for text in ["x*y = 1", "x - x = 1", "x + y > 2; x = 1", "2x + 3", "2x + 3y = 7"]:
            with self.subTest(text=text), self.assertRaises(ValueError):
                solve(text)

    def test_singular_system_raises(self):
        with self.assertRaises(ValueError):
            solve("x + y = 2; 2x + 2y = 4")


if __name__ == "__main__":
    unittest.main()
