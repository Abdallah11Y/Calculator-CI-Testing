import unittest
from calculator import Calculator


class TestAddSub(unittest.TestCase):
    def setUp(self):
        self.calc = Calculator()

    def test_add_positive(self):
        self.assertEqual(self.calc.add(2, 3), 5)

    def test_add_negative(self):
        self.assertEqual(self.calc.add(-2, -3), -5)

    def test_add_zero(self):
        self.assertEqual(self.calc.add(7, 0), 7)

    def test_add_decimal(self):
        self.assertAlmostEqual(self.calc.add(0.1, 0.2), 0.3)

    def test_sub_positive(self):
        self.assertEqual(self.calc.sub(8, 3), 5)

    def test_sub_negative_result(self):
        self.assertEqual(self.calc.sub(3, 8), -5)

    def test_sub_negative_operand(self):
        self.assertEqual(self.calc.sub(5, -2), 7)

    def test_sub_same_numbers(self):
        self.assertEqual(self.calc.sub(4, 4), 0)
