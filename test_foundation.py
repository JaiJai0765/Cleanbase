"""Basic checks for BaseCleaner and Dataset.

Run from the project root (the folder that contains cleanbase/):
    python -m unittest tests.test_foundation -v
"""

import os
import tempfile
import unittest

import pandas as pd

from cleanbase import BaseCleaner, Dataset


class LowerColumnsCleaner(BaseCleaner):
    """A tiny cleaner just for testing that inheriting from BaseCleaner works."""

    def clean(self, data):
        result = data.copy()
        result.columns = [name.lower() for name in result.columns]
        return result


class TestBaseCleaner(unittest.TestCase):
    def test_cannot_create_base_cleaner(self):
        with self.assertRaises(TypeError):
            BaseCleaner()

    def test_subclass_must_have_clean(self):
        class NoCleanMethod(BaseCleaner):
            pass

        with self.assertRaises(TypeError):
            NoCleanMethod()

    def test_subclass_works(self):
        df = pd.DataFrame({"NAME": ["Ana"]})
        cleaner = LowerColumnsCleaner()
        self.assertIsInstance(cleaner, BaseCleaner)
        self.assertEqual(list(cleaner.clean(df).columns), ["name"])
        self.assertEqual(list(df.columns), ["NAME"])  # original unchanged


class TestDataset(unittest.TestCase):
    def setUp(self):
        self.df = pd.DataFrame({
            "name": ["Ana", "Ben", "Ben", None],
            "age": [20, 21, 21, 22],
        })

    def test_rejects_non_dataframe(self):
        with self.assertRaises(TypeError):
            Dataset([1, 2, 3])

    def test_get_data_returns_copy(self):
        ds = Dataset(self.df)
        copy = ds.get_data()
        copy.loc[0, "name"] = "CHANGED"
        self.assertEqual(ds.get_data().loc[0, "name"], "Ana")

    def test_inspect(self):
        info = Dataset(self.df).inspect()
        self.assertEqual(info["rows"], 4)
        self.assertEqual(info["columns"], 2)
        self.assertEqual(info["missing_values"], {"name": 1, "age": 0})
        self.assertEqual(info["duplicate_rows"], 1)
        self.assertEqual(set(info["column_types"]), {"name", "age"})

    def test_len_repr_and_equal(self):
        ds = Dataset(self.df)
        self.assertEqual(len(ds), 4)
        self.assertEqual(repr(ds), "Dataset(rows=4, columns=2)")
        self.assertEqual(ds, Dataset(self.df))
        self.assertNotEqual(ds, Dataset(self.df.head(2)))

    def test_load_csv(self):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "sample.csv")
            self.df.to_csv(path, index=False)
            ds = Dataset.load_csv(path)
        self.assertEqual(len(ds), 4)

    def test_load_csv_missing_file(self):
        with self.assertRaises(FileNotFoundError):
            Dataset.load_csv("no_such_file.csv")


if __name__ == "__main__":
    unittest.main()
