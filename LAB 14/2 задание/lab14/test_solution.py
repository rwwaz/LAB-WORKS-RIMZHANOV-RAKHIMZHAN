import unittest
from solution import find_price


class FindPriceTests(unittest.TestCase):
    def setUp(self):
        self.catalog = {"A1": 500, "B2": 1200, "FREE": 0}

    def test_existing_code(self):
        self.assertEqual(find_price(self.catalog, "B2"), 1200)

    def test_missing_code(self):
        self.assertIsNone(find_price(self.catalog, "ZZ"))

    def test_empty_catalog(self):
        self.assertIsNone(find_price({}, "A1"))

    def test_zero_price_is_not_missing(self):
        self.assertEqual(find_price(self.catalog, "FREE"), 0)

    def test_first_and_last_items(self):
        self.assertEqual(find_price(self.catalog, "A1"), 500)
        self.assertEqual(find_price(self.catalog, "FREE"), 0)

    # Творческое задание: поиск без учета регистра и лишних пробелов
    def test_code_case_and_spaces_ignored(self):
        self.assertEqual(find_price(self.catalog, " b2 "), 1200)
        self.assertEqual(find_price(self.catalog, "a1"), 500)


if __name__ == "__main__":
    unittest.main()
