"""Unit tests for Dataset.

Run from the project root (the folder that contains cleanbase/):
    python -m unittest tests.test_dataset -v
"""

import os
import tempfile
import unittest

import pandas as pd

from cleanbase import Dataset

SAMPLE_CSV = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "data",
    "sampledata_dirty_cafe_sales.csv",
)


class TestDatasetCreation(unittest.TestCase):
    def setUp(self):
        self.df = pd.DataFrame({
            "name": ["Ana", "Ben", "Ben", None],
            "age": [20, 21, 21, 22],
        })

    def test_rejects_non_dataframe(self):
        for bad in ([1, 2, 3], {"a": [1]}, None, "text", pd.Series([1])):
            with self.subTest(bad=bad):
                with self.assertRaises(TypeError):
                    Dataset(bad)

    def test_stores_a_copy_of_the_input(self):
        # Arrange
        ds = Dataset(self.df)
        # Act: change the original after creating the Dataset
        self.df.loc[0, "name"] = "CHANGED"
        # Assert: the Dataset is not affected
        self.assertEqual(ds.get_data().loc[0, "name"], "Ana")

    def test_get_data_returns_equal_dataframe(self):
        ds = Dataset(self.df)
        pd.testing.assert_frame_equal(ds.get_data(), self.df)

    def test_get_data_returns_copy(self):
        ds = Dataset(self.df)
        copy = ds.get_data()
        copy.loc[0, "name"] = "CHANGED"
        self.assertEqual(ds.get_data().loc[0, "name"], "Ana")


class TestDatasetInspect(unittest.TestCase):
    def test_inspect_values(self):
        df = pd.DataFrame({
            "name": ["Ana", "Ben", "Ben", None],
            "age": [20, 21, 21, 22],
        })
        info = Dataset(df).inspect()
        self.assertEqual(info["rows"], 4)
        self.assertEqual(info["columns"], 2)
        self.assertEqual(info["missing_values"], {"name": 1, "age": 0})
        self.assertEqual(info["duplicate_rows"], 1)
        self.assertEqual(set(info["column_types"]), {"name", "age"})

    def test_inspect_keys(self):
        info = Dataset(pd.DataFrame({"a": [1]})).inspect()
        self.assertEqual(
            set(info),
            {"rows", "columns", "missing_values",
             "duplicate_rows", "column_types"},
        )

    def test_inspect_returns_dict(self):
        self.assertIsInstance(Dataset(pd.DataFrame({"a": [1]})).inspect(), dict)

    def test_inspect_empty_dataframe(self):
        info = Dataset(pd.DataFrame()).inspect()
        self.assertEqual(info["rows"], 0)
        self.assertEqual(info["columns"], 0)
        self.assertEqual(info["duplicate_rows"], 0)

    def test_inspect_does_not_change_data(self):
        df = pd.DataFrame({"a": [1, 1, None]})
        ds = Dataset(df)
        ds.inspect()
        pd.testing.assert_frame_equal(ds.get_data(), df)


class TestDatasetDunderMethods(unittest.TestCase):
    def setUp(self):
        self.df = pd.DataFrame({"name": ["Ana", "Ben"], "age": [20, 21]})

    def test_len(self):
        self.assertEqual(len(Dataset(self.df)), 2)

    def test_repr(self):
        self.assertEqual(repr(Dataset(self.df)), "Dataset(rows=2, columns=2)")

    def test_equal_datasets(self):
        self.assertEqual(Dataset(self.df), Dataset(self.df.copy()))

    def test_different_datasets(self):
        self.assertNotEqual(Dataset(self.df), Dataset(self.df.head(1)))

    def test_not_equal_to_other_types(self):
        self.assertFalse(Dataset(self.df) == self.df)
        self.assertFalse(Dataset(self.df) == "Dataset")


class TestDatasetLoadCsv(unittest.TestCase):
    def test_load_csv_returns_dataset(self):
        df = pd.DataFrame({"name": ["Ana", "Ben"], "age": [20, 21]})
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "sample.csv")
            df.to_csv(path, index=False)
            ds = Dataset.load_csv(path)
        self.assertIsInstance(ds, Dataset)
        self.assertEqual(len(ds), 2)
        pd.testing.assert_frame_equal(ds.get_data(), df)

    def test_load_csv_missing_file(self):
        with self.assertRaises(FileNotFoundError):
            Dataset.load_csv("no_such_file.csv")

    def test_load_csv_empty_file(self):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "empty.csv")
            open(path, "w").close()
            with self.assertRaises(ValueError):
                Dataset.load_csv(path)

    def test_load_project_sample_csv(self):
        if not os.path.isfile(SAMPLE_CSV):
            self.skipTest("sample CSV not found in the data folder")
        ds = Dataset.load_csv(SAMPLE_CSV)
        self.assertGreater(len(ds), 0)
        self.assertEqual(ds.inspect()["rows"], len(ds))


if __name__ == "__main__":
    unittest.main()
