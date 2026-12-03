import unittest

from lab13 import first_error_index, is_balanced


class BracketsTests(unittest.TestCase):
    def test_correct_mixed(self):
        self.assertTrue(is_balanced("()[]{}"))
        self.assertTrue(is_balanced("{[()]}"))

    def test_empty_string(self):
        self.assertTrue(is_balanced(""))

    def test_duplicate_pairs(self):
        self.assertTrue(is_balanced("(())()"))

    def test_wrong_order(self):
        self.assertFalse(is_balanced("([)]"))

    def test_closing_on_empty_stack(self):
        self.assertFalse(is_balanced(")"))
        self.assertEqual(first_error_index(")("), 0)

    def test_unclosed_opening(self):
        self.assertFalse(is_balanced("(("))
        self.assertEqual(first_error_index("(()"), 0)

    def test_other_symbols_ignored(self):
        self.assertTrue(is_balanced("a(b[c]d)e"))

    def test_error_position(self):
        self.assertEqual(first_error_index("([)]"), 2)
        self.assertIsNone(first_error_index("{}"))


if __name__ == "__main__":
    unittest.main()
