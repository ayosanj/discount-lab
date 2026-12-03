import unittest

from discount import calculate_discounted_price


class TestCalculateDiscountedPrice(unittest.TestCase):
    def test_twenty_percent_discount(self):
        self.assertEqual(calculate_discounted_price(100, 20), 80)

    def test_full_discount(self):
        self.assertEqual(calculate_discounted_price(100, 100), 0)

    def test_zero_percent_discount(self):
        self.assertEqual(calculate_discounted_price(100, 0), 100)


if __name__ == "__main__":
    unittest.main()
