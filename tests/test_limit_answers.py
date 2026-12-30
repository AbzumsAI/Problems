from fractions import Fraction
from pathlib import Path
import runpy
import unittest

from sympy import Rational, oo, sqrt

import s4p1
import s4p3
import s4p4
import s4p5
import s4p6
import s4p8
import s4p9


class LimitAnswerTest(unittest.TestCase):
    def test_isolated_value_does_not_change_limit(self):
        self.assertEqual(s4p1.f(0), 0)
        for value in (-1, -1e-8, 1e-8, 1):
            self.assertEqual(s4p1.f(value), 1)

    def test_sign_and_rational_have_different_one_sided_limits(self):
        self.assertEqual((s4p3.left, s4p3.right), (-1, 1))
        self.assertEqual((s4p4.left, s4p4.right), (-Rational(1, 5), Rational(1, 5)))

    def test_square_root_domain(self):
        self.assertEqual(s4p5.limit_value(2), 3)
        self.assertEqual(s4p5.limit_value(0), sqrt(5))
        self.assertEqual(s4p5.limit_value(-Rational(5, 2)), 0)
        with self.assertRaises(ValueError):
            s4p5.limit_value(-3)

    def test_reciprocal_square_diverges_on_both_sides(self):
        self.assertEqual((s4p6.left, s4p6.right), (oo, oo))

    def test_sine_bounds_meet(self):
        self.assertEqual((s4p8.lower, s4p8.upper), (0, 0))

    def test_floor_expression_has_correct_bounds(self):
        for value in (Fraction(-1, 2), Fraction(-3, 7), Fraction(-3, 100)):
            self.assertLessEqual(1, s4p9.expression(value))
            self.assertLess(s4p9.expression(value), 1 - value)
        self.assertEqual(s4p9.expression(Fraction(-3, 7)), Fraction(9, 7))

    def test_traffic_rate_matches_at_both_joins(self):
        path = Path(__file__).resolve().parents[1] / "s6p-bonus.py"
        example = runpy.run_path(str(path))
        a, b = example["middle_coefficients"]()
        self.assertEqual((a, b), (-6, 3))
        self.assertEqual(a + 8 * b, example["before_eight"](8))
        self.assertEqual(a + 16 * b, example["after_sixteen"](16))
        self.assertEqual(a + 12 * b, 30)
