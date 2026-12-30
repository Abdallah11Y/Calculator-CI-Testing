import unittest
from calculator import Calculator


class TestCalculator(unittest.TestCase):
    def test_create_calculator(self):
        self.assertIsInstance(Calculator(), Calculator)


if __name__ == '__main__':
    unittest.main()
