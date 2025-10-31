import unittest
from calculator import Calculator

def integration_add_and_divide(a, b, c):
    calc = Calculator()
    sum_result = calc.add(a, b)
    return calc.divide(sum_result, c)

class TestCalculatorIntegration(unittest.TestCase):
    def test_add_and_divide(self):
        result = integration_add_and_divide(4, 6, 2)
        self.assertEqual(result, 5)

    def test_add_and_divide_by_zero(self):
        with self.assertRaises(ValueError):
            integration_add_and_divide(1, 1, 0)

if __name__ == "__main__":
    unittest.main()
