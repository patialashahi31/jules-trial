import unittest
from apps.calculator.main import sum_two_numbers

class TestCalculator(unittest.TestCase):
    def test_sum_integers(self):
        self.assertEqual(sum_two_numbers(1, 2), 3)

    def test_sum_floats(self):
        self.assertAlmostEqual(sum_two_numbers(1.5, 2.5), 4.0)

    def test_sum_negative(self):
        self.assertEqual(sum_two_numbers(-1, -1), -2)

    def test_sum_mixed(self):
        self.assertEqual(sum_two_numbers(-5, 10), 5)

if __name__ == '__main__':
    unittest.main()
