import unittest

from lib.calculator import Calculator



class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_adds(self):
        self.assertEqual(self.calculator.add(2, 3), 5)

    def test_subtracts(self):
        self.assertEqual(self.calculator.subtract(3, 2), 1)

    def test_multiplies(self):
        self.assertEqual(self.calculator.multiply(-3, 2), -6)

    def test_divides(self):
        self.assertEqual(self.calculator.divide(12, 3), 4)

    def test_divides_decimal(self):
        self.assertAlmostEqual(self.calculator.divide(5, 2), 2.5)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            self.calculator.divide(10, 0)


if __name__ == "__main__":
    unittest.main()