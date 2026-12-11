import unittest
from isin_check import isin_is_valid


class TestIsinValidator(unittest.TestCase):
    def test_valid_isins(self):
        self.assertTrue(isin_is_valid("US0378331005"))
        self.assertTrue(isin_is_valid("LU2128008567"))

    def test_lowercase_and_whitespace(self):
        self.assertTrue(isin_is_valid("  de0005810055 "))

    def test_invalid_check_digit(self):
        self.assertFalse(isin_is_valid("US0378331004"))

    def test_invalid_format(self):
        self.assertFalse(isin_is_valid("XX"))
        self.assertFalse(isin_is_valid("120378331005"))


if __name__ == "__main__":
    unittest.main()