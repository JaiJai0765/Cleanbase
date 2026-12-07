
"""test_text.py - tests for TextCleaner."""

import unittest
import pandas as pd

from cleanbase.text import TextCleaner


class TestTextCleaner(unittest.TestCase):

    def test_strip_spaces(self):
        data = pd.DataFrame({"name": [" Maria "]})
        cleaner = TextCleaner(columns=["name"])

        result = cleaner.strip_spaces(data)

        self.assertEqual(result["name"][0], "Maria")

    def test_lowercase(self):
        data = pd.DataFrame({"name": ["MARIA"]})
        cleaner = TextCleaner(columns=["name"], case="lower")

        result = cleaner.standardize_case(data)

        self.assertEqual(result["name"][0], "maria")

    def test_uppercase(self):
        data = pd.DataFrame({"name": ["Maria"]})
        cleaner = TextCleaner(columns=["name"], case="upper")

        result = cleaner.standardize_case(data)

        self.assertEqual(result["name"][0], "MARIA")

    def test_title_case(self):
        data = pd.DataFrame({"name": ["maria santos"]})
        cleaner = TextCleaner(columns=["name"], case="title")

        result = cleaner.standardize_case(data)

        self.assertEqual(result["name"][0], "Maria Santos")

    def test_missing_value_preservation(self):
        data = pd.DataFrame({"name": [None]})
        cleaner = TextCleaner(columns=["name"])

        result = cleaner.clean(data)

        self.assertIsNone(result["name"][0])

    def test_numerical_preservation(self):
        data = pd.DataFrame({"name": [123]})
        cleaner = TextCleaner(columns=["name"])

        result = cleaner.clean(data)

        self.assertEqual(result["name"][0], 123)

    def test_original_data_unchanged(self):
        data = pd.DataFrame({"name": [" MARIA "]})
        cleaner = TextCleaner(columns=["name"])

        cleaner.clean(data)

        self.assertEqual(data["name"][0], " MARIA ")


if __name__ == "__main__":
    unittest.main()
