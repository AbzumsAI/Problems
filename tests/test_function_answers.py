from contextlib import redirect_stdout
from fractions import Fraction
from io import StringIO
from pathlib import Path
import runpy
import unittest

from sympy import Rational, diff, simplify, sqrt, symbols

import s2p1
import s2p2
import s2p4
import s2p9
import s2p10
import s3p2

ROOT = Path(__file__).resolve().parents[1]


class FunctionAnswerTest(unittest.TestCase):
    def test_functional_equation_from_session_two(self):
        self.assertEqual(s2p1.f(-1), 0)
        for x in (Fraction(-1, 2), 0, Fraction(1, 2), 2):
            self.assertEqual(s2p1.f(4 * x + 1) + 2 * s2p1.f(3), 2 * x + 5)

    def test_inverse_relation_keeps_sign(self):
        for value in (-Rational(3, 5), 0, Rational(3, 5)):
            y = s2p2.y.subs(s2p2.x, value)
            self.assertEqual(y / sqrt(1 + y**2), value)

    def test_radical_identity(self):
        for value in (0, 1, 2, 5):
            difference = s2p4.f + s2p4.g - s2p4.combined
            self.assertEqual(simplify(difference.subs(s2p4.x, value)), 0)

    def test_injectivity_examples(self):
        with redirect_stdout(StringIO()) as output:
            answer = runpy.run_path(str(ROOT / "s2p7-8.py"), run_name="__main__")
        x = answer["x"]
        self.assertEqual(answer["quadratic"].subs(x, -1), answer["quadratic"].subs(x, 0))
        self.assertEqual(diff(answer["cubic"], x), 3 * x**2 + 5)
        self.assertEqual(simplify(diff(answer["rational"], x) - answer["rational_derivative"]), 0)
        for label in ("7:", "8a:", "8b:", "8c:", "8d:"):
            self.assertIn(label, output.getvalue())

    def test_integer_mapping_explains_zero(self):
        for value in range(-5, 6):
            self.assertEqual(s2p9.f(s2p9.inverse(value)), value)
        self.assertEqual(s2p9.f(0), s2p9.f(1))

    def test_inverse_functions(self):
        x, y = s2p10.x, s2p10.y
        for function, inverse, _ in s2p10.functions:
            for value in (-2, 0, 1):
                image = function.subs(x, value)
                self.assertEqual(simplify(inverse.subs(y, image)), value)
            for value in (0, 1, 2):
                if value != 0 or inverse.subs(y, value).is_finite:
                    self.assertEqual(simplify(function.subs(x, inverse.subs(y, value))), value)

    def test_functional_equation_includes_nonzero_intercepts(self):
        x, y = s3p2.x, symbols("y", real=True)
        f = s3p2.solution
        self.assertEqual(simplify(x * f - y * f.subs(x, y) - (x - y) * f.subs(x, x + y)), 0)
        self.assertEqual(f.subs(x, 0), s3p2.b)
