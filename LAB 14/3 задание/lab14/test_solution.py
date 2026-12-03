import unittest
from solution import cart_total


class CartTotalTests(unittest.TestCase):
    def test_single_item(self):
        self.assertEqual(cart_total([(100, 3)]), 300)

    def test_several_items(self):
        self.assertEqual(cart_total([(100, 2), (50, 1), (10, 5)]), 300)

    def test_empty_cart(self):
        self.assertEqual(cart_total([]), 0)

    def test_zero_price(self):
        self.assertEqual(cart_total([(0, 4), (20, 2)]), 40)

    def test_negative_price(self):
        with self.assertRaises(ValueError):
            cart_total([(-1, 2)])

    def test_zero_quantity(self):
        with self.assertRaises(ValueError):
            cart_total([(10, 0)])

    def test_fractional_prices(self):
        self.assertAlmostEqual(cart_total([(9.99, 3), (0.5, 2)]), 30.97)

    # Творческое задание: скидка на корзину в процентах (0-100)
    def test_discount(self):
        self.assertAlmostEqual(cart_total([(1000, 1), (500, 2)], 10), 1800)

    def test_invalid_discount(self):
        with self.assertRaises(ValueError):
            cart_total([(100, 1)], 101)


if __name__ == "__main__":
    unittest.main()
