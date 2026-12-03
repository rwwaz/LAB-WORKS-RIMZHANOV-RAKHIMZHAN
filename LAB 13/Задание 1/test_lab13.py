import os
import tempfile
import unittest

from lab13 import ShoppingList


class ShoppingListTests(unittest.TestCase):
    def setUp(self):
        self.shop = ShoppingList()

    def test_add_and_show(self):
        self.shop.add("Молоко")
        self.shop.add("Хлеб")
        self.assertEqual(self.shop.show(), ["Молоко", "Хлеб"])

    def test_empty_list(self):
        self.assertEqual(self.shop.show(), [])

    def test_duplicate_ignored(self):
        self.assertTrue(self.shop.add("Молоко"))
        self.assertFalse(self.shop.add("  молоко "))
        self.assertEqual(self.shop.show(), ["Молоко"])

    def test_remove_missing(self):
        self.shop.add("Хлеб")
        self.assertFalse(self.shop.remove("Сыр"))
        self.assertEqual(self.shop.show(), ["Хлеб"])

    def test_remove_last_item_gives_empty_list(self):
        self.shop.add("Хлеб")
        self.assertTrue(self.shop.remove("хлеб"))
        self.assertEqual(self.shop.show(), [])

    def test_empty_name_rejected(self):
        with self.assertRaises(ValueError):
            self.shop.add("   ")

    def test_json_roundtrip(self):
        self.shop.add("Яйца")
        self.shop.add("Сыр")
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "list.json")
            self.shop.save_json(path)
            other = ShoppingList()
            other.load_json(path)
        self.assertEqual(other.show(), ["Яйца", "Сыр"])


if __name__ == "__main__":
    unittest.main()
