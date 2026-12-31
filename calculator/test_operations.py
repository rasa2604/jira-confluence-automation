import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import main
from operations import add, subtract


class OperationTests(unittest.TestCase):
    def test_add_positive_numbers(self):
        self.assertEqual(add(7, 3), 10)

    def test_add_negative_numbers(self):
        self.assertEqual(add(-7, -3), -10)

    def test_add_zero(self):
        self.assertEqual(add(0, 3), 3)

    def test_add_decimal_numbers(self):
        self.assertAlmostEqual(add(1.25, 2.5), 3.75)

    def test_subtract_positive_numbers(self):
        self.assertEqual(subtract(7, 3), 4)

    def test_subtract_negative_numbers(self):
        self.assertEqual(subtract(-7, -3), -4)

    def test_subtract_zero(self):
        self.assertEqual(subtract(7, 0), 7)

    def test_subtract_decimal_numbers(self):
        self.assertAlmostEqual(subtract(2.5, 1.25), 1.25)


class MainTests(unittest.TestCase):
    @patch("builtins.input", side_effect=["7", "3"])
    def test_main_prints_sum_and_difference(self, mock_input):
        output = io.StringIO()

        with redirect_stdout(output):
            main.main()

        self.assertEqual(
            output.getvalue(),
            "Sum: 10.0\n"
            "Difference: 4.0\n",
        )


if __name__ == "__main__":
    unittest.main()
