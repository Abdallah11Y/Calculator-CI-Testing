import unittest
from calculator import Calculator


class TestPowerMod(unittest.TestCase):
    def setUp(self):
        self.calc = Calculator()

    def test_power_positive(self):
        self.assertEqual(self.calc.power(2, 3), 8)

    def test_power_zero_exponent(self):
        self.assertEqual(self.calc.power(5, 0), 1)

    def test_power_negative_exponent(self):
        self.assertAlmostEqual(self.calc.power(2, -2), 0.25)

    def test_power_negative_base(self):
        self.assertEqual(self.calc.power(-2, 3), -8)

    def test_mod_positive(self):
        self.assertEqual(self.calc.mod(10, 3), 1)

    def test_mod_exact_multiple(self):
        self.assertEqual(self.calc.mod(12, 3), 0)

    def test_mod_negative(self):
        self.assertEqual(self.calc.mod(-10, 3), 2)

    def test_mod_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            self.calc.mod(10, 0)
