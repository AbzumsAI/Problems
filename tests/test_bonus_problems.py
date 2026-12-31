from pathlib import Path
import runpy
import subprocess
import sys
import unittest

from sympy import Rational, expand, symbols


ROOT = Path(__file__).resolve().parents[1]


class BonusProblemTest(unittest.TestCase):
    def test_equal_power_sums(self):
        script = runpy.run_path(str(ROOT / "s1p-bonus.py"))
        x, y = symbols("x y", real=True)
        s, p = script["s"], script["p"]
        substitutions = {s: x + y, p: x * y}
        self.assertEqual(expand(script["cube_sum"].subs(substitutions) - (x**3 + y**3)), 0)
        self.assertEqual(expand(script["fifth_sum"].subs(substitutions) - (x**5 + y**5)), 0)
        pairs = [(-1, -1), (-1, 0), (0, 0), (1, 0), (1, 1)]
        self.assertEqual(script["possible_sums"](), tuple(a + b for a, b in pairs))
        for a, b in pairs:
            self.assertEqual(a + b, a**3 + b**3)
            self.assertEqual(a + b, a**5 + b**5)

    def test_identity_on_natural_numbers(self):
        identity = runpy.run_path(str(ROOT / "s2p-bonus.py"))["solution"]
        self.assertEqual(identity(0), 0)
        self.assertEqual(identity(1), 1)
        for left in range(8):
            for right in range(8):
                self.assertEqual(identity(left + right), identity(left) + identity(right))
        with self.assertRaises(ValueError):
            identity(-1)

    def test_session_three_functional_equation(self):
        script = runpy.run_path(str(ROOT / "s3p-bonus.py"))
        x = script["x"]
        f = script["solution"]
        self.assertEqual(f.subs(x, 1), 2)
        self.assertEqual(script["equation_residual"](), 0)
        for value in (Rational(-9, 4), 0, Rational(3, 7)):
            self.assertEqual(f.subs(x, value), value + 1)

    def test_session_four_runs_the_affine_answer(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "s4p-bonus.py")],
            check=True, capture_output=True, text=True,
        )
        self.assertIn("a*x + b", result.stdout)
