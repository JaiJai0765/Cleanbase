
"""Unit tests for the DuplicateCleaner class."""

import unittest
import pandas as pd

from cleanbase.duplicates import DuplicateCleaner
from cleanbase.base import BaseCleaner

class TestDuplicateCleaner(unittest.TestCase):
    """Test the functionality of DuplicateCleaner."""

    def setUp(self):
        """Prepare sample data before each test."""
        self.data = pd.DataFrame({
            "ID": [1, 1, 2],
            "Name": ["A", "A", "B"],
            "Value": [10, 10, 20]
    })

        self.cleaner = DuplicateCleaner()

    def test_inheritance(self):
        """Verify inheritance from BaseCleaner."""
        self.assertIsInstance(self.cleaner, BaseCleaner)

    def test_count_duplicates(self):
        """Verify the number of exact duplicate records."""
        result = self.cleaner.count_duplicates(self.data)

        self.assertEqual(result, 1)

    def test_remove_duplicates(self):
        """Verify that the first occurrence is retained."""
        expected = self.data.iloc[[0, 2]].copy()

        result = self.cleaner.remove_duplicates(self.data)

        pd.testing.assert_frame_equal(result, expected)

    def test_clean(self):
        """Verify the shared cleaning method."""
        expected = self.data.iloc[[0, 2]].copy()

        result = self.cleaner.clean(self.data)

        pd.testing.assert_frame_equal(result, expected)

    def test_subset(self):
        """Verify duplicate detection using selected columns."""
        data = pd.DataFrame({
            "ID": [1, 1, 2],
            "Name": ["A", "B", "C"]
        })

        cleaner = DuplicateCleaner(subset=["ID"])

        self.assertEqual(
            cleaner.count_duplicates(data), 1
        )

    def test_original_data_unchanged(self):
        """Verify that the original DataFrame is preserved."""
        original = self.data.copy(deep=True)

        self.cleaner.clean(self.data)

        pd.testing.assert_frame_equal(self.data, original)

    def test_invalid_dataframe(self):
        """Verify rejection of invalid input."""
        with self.assertRaises(TypeError):
            self.cleaner.clean(["Coffee", "Cake"])

    def test_invalid_column(self):
        """Verify rejection of nonexistent columns."""
        cleaner = DuplicateCleaner(subset=["Invalid"])

        with self.assertRaises(KeyError):
            cleaner.clean(self.data)

    def test_no_duplicates(self):
        """Verify that unique records remain unchanged."""
        data = pd.DataFrame({
            "ID": [1, 2, 3],
            "Value": [10, 20, 30]
        })

        self.assertEqual(
            self.cleaner.count_duplicates(data), 0
        )

        result = self.cleaner.clean(data)
        pd.testing.assert_frame_equal(result, data)

    def test_empty_dataframe(self):
        """Verify that empty DataFrames are handled."""
        data = pd.DataFrame(columns=["ID", "Value"])

        self.assertEqual(
            self.cleaner.count_duplicates(data), 0
        )

        self.assertTrue(self.cleaner.clean(data).empty)

    def test_subset_encapsulation(self):
        """Verify that the internal subset is protected."""
        columns = ["ID"]
        cleaner = DuplicateCleaner(subset=columns)

        columns.append("Value")

        returned_subset = cleaner.subset
        returned_subset.append("Name")

        self.assertEqual(cleaner.subset, ["ID"])

    def test_remove_duplicates_subset(self):
        """Verify duplicate removal using selected columns."""
        data = pd.DataFrame({
            "ID": [1, 1, 2],
            "Value": [10, 20, 30]
        })

        cleaner = DuplicateCleaner(subset=["ID"])

        expected = data.iloc[[0, 2]].copy()
        result = cleaner.clean(data)

        pd.testing.assert_frame_equal(result, expected)

if __name__ == "__main__":
    unittest.main()