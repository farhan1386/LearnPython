"""Automated unit testing and exception assertions using built-in unittest."""

import unittest


def calculate_discount(price: float, discount_percent: float) -> float:
    if discount_percent < 0 or discount_percent > 100:
        raise ValueError("Discount must be between 0 and 100.")
    return price * (1 - discount_percent / 100)


class TestDiscountCalculator(unittest.TestCase):
    def test_valid_discount(self) -> None:
        self.assertEqual(calculate_discount(1000, 20), 800.0)
        self.assertEqual(calculate_discount(500, 0), 500.0)

    def test_invalid_discount_raises_error(self) -> None:
        with self.assertRaises(ValueError):
            calculate_discount(1000, -10)
        with self.assertRaises(ValueError):
            calculate_discount(1000, 150)


if __name__ == "__main__":
    unittest.main()