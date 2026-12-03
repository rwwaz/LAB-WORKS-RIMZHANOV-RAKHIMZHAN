import unittest
from solution import rectangle_area


class RectangleAreaTests(unittest.TestCase):
    def test_normal(self):
        self.assertEqual(rectangle_area(3, 4), 12)

    def test_square(self):
        self.assertEqual(rectangle_area(5, 5), 25)

    def test_small_side(self):
        self.assertAlmostEqual(rectangle_area(0.001, 1000), 1)

    def test_zero_side(self):
        with self.assertRaises(ValueError):
            rectangle_area(0, 5)

    def test_negative_side(self):
        with self.assertRaises(ValueError):
            rectangle_area(-2, 5)

    def test_fractional(self):
        self.assertAlmostEqual(rectangle_area(2.5, 4), 10)

    # Творческое задание: нестроковые/нечисловые стороны недопустимы
    def test_non_numeric_side(self):
        with self.assertRaises(ValueError):
            rectangle_area("3", 4)
        with self.assertRaises(ValueError):
            rectangle_area(3, None)


if __name__ == "__main__":
    unittest.main()
