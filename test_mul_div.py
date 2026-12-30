import unittest
from calculator import Calculator


class TestMulDiv(unittest.TestCase):
    def setUp(self):
        self.calc = Calculator()

    def test_mul_positive(self):
        self.assertEqual(self.calc.mul(4, 3), 12)

    def test_mul_negative(self):
        self.assertEqual(self.calc.mul(-4, 3), -12)

    def test_mul_zero(self):
        self.assertEqual(self.calc.mul(4, 0), 0)

    def test_mul_decimal(self):
        self.assertAlmostEqual(self.calc.mul(2.5, 0.4), 1.0)

    def test_div_positive(self):
        self.assertEqual(self.calc.div(12, 3), 4)

    def test_div_fraction(self):
        self.assertAlmostEqual(self.calc.div(1, 4), 0.25)

    def test_div_negative(self):
        self.assertEqual(self.calc.div(-12, 3), -4)

    def test_div_zero_numerator(self):
        self.assertEqual(self.calc.div(0, 4), 0)

    def test_div_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            self.calc.div(4, 0)
