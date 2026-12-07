"""Unit tests for BaseCleaner.

Run from the project root (the folder that contains cleanbase/):
    python -m unittest tests.test_base -v
"""

import unittest

import pandas as pd

from cleanbase import BaseCleaner


class LowerColumnsCleaner(BaseCleaner):
    """A tiny cleaner used only to test that inheriting from BaseCleaner works."""

    def clean(self, data):
        self._validate_dataframe(data)
        result = data.copy()
        result.columns = [name.lower() for name in result.columns]
        return result


class TestBaseCleanerContract(unittest.TestCase):
    """BaseCleaner is an abstract class with one required method: clean()."""

    def test_cannot_create_base_cleaner(self):
        with self.assertRaises(TypeError):
            BaseCleaner()

    def test_subclass_without_clean_cannot_be_created(self):
        class NoCleanMethod(BaseCleaner):
            pass

        with self.assertRaises(TypeError):
            NoCleanMethod()

    def test_subclass_with_clean_is_a_base_cleaner(self):
        cleaner = LowerColumnsCleaner()
        self.assertIsInstance(cleaner, BaseCleaner)

    def test_subclass_clean_returns_dataframe(self):
        # Arrange
        df = pd.DataFrame({"NAME": ["Ana"]})
        # Act
        result = LowerColumnsCleaner().clean(df)
        # Assert
        self.assertIsInstance(result, pd.DataFrame)
        self.assertEqual(list(result.columns), ["name"])

    def test_subclass_clean_does_not_change_original(self):
        df = pd.DataFrame({"NAME": ["Ana"]})
        LowerColumnsCleaner().clean(df)
        self.assertEqual(list(df.columns), ["NAME"])


class TestValidateDataframe(unittest.TestCase):
    """_validate_dataframe() is inherited by every cleaner."""

    def test_accepts_dataframe(self):
        df = pd.DataFrame({"a": [1]})
        self.assertIsNone(LowerColumnsCleaner()._validate_dataframe(df))

    def test_accepts_empty_dataframe(self):
        self.assertIsNone(
            LowerColumnsCleaner()._validate_dataframe(pd.DataFrame())
        )

    def test_rejects_other_types(self):
        cleaner = LowerColumnsCleaner()
        bad_inputs = [[1, 2, 3], {"a": [1]}, None, "text", 123, pd.Series([1])]
        for bad in bad_inputs:
            with self.subTest(bad=bad):
                with self.assertRaises(TypeError):
                    cleaner._validate_dataframe(bad)

    def test_clean_rejects_non_dataframe(self):
        with self.assertRaises(TypeError):
            LowerColumnsCleaner().clean([1, 2, 3])


if __name__ == "__main__":
    unittest.main()
