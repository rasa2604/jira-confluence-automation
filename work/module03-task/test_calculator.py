import unittest

from calculator import add, multiply, subtract


class CalculatorTests(unittest.TestCase):
    def test_operations(self):
        for func, expected in (
            (add, 10),
            (subtract, 4),
            (multiply, 21),
        ):
            with self.subTest(operation=func.__name__):
                self.assertEqual(func(7, 3), expected)


if __name__ == "__main__":
    unittest.main()
