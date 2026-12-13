"""Unit and integration tests for CleaningPipeline."""

import unittest
import pandas as pd
from cleanbase import (
    BaseCleaner, Dataset, CleaningPipeline, TextCleaner,
    MissingValueCleaner, DuplicateCleaner
)

class InvalidCleaner(BaseCleaner):
    def clean(self, data):
        return None

class TestCleaningPipeline(unittest.TestCase):
    def setUp(self):
        self.data = pd.DataFrame({
            "Name": [" Ana ", "ANA", "Ben", "Maria"],
            "Age": [20., 20., None, 30.]
        })
        self.dataset = Dataset(self.data)
        self.pipeline = CleaningPipeline(self.dataset)

    def register_cleaners(self):
        self.pipeline.add_cleaner(TextCleaner(["Name"]))
        self.pipeline.add_cleaner(MissingValueCleaner("mean"))
        self.pipeline.add_cleaner(DuplicateCleaner())

    def test_integration(self):
        self.register_cleaners()
        expected = pd.DataFrame({
            "Name": ["ana", "ben", "maria"],
            "Age": [20., 70 / 3, 30.]
        }, index=[0, 2, 3])
        pd.testing.assert_frame_equal(self.pipeline.run(), expected)

    def test_report(self):
        self.register_cleaners()
        self.pipeline.run()
        expected = {
            "before": {"rows": 4, "columns": 2, "missing_values": 1, "duplicate_rows": 0},
            "after": {"rows": 3, "columns": 2, "missing_values": 0, "duplicate_rows": 0},
            "rows_removed": 1
        }
        self.assertEqual(self.pipeline.generate_report(), expected)

    def test_execution_order(self):
        self.pipeline.add_cleaner(DuplicateCleaner())
        self.pipeline.add_cleaner(TextCleaner(["Name"]))
        self.assertEqual(len(self.pipeline.run()), 4)
        self.assertEqual(self.pipeline.generate_report()["after"]["duplicate_rows"], 1)

    def test_original_dataset_unchanged(self):
        self.register_cleaners()
        self.pipeline.run()
        pd.testing.assert_frame_equal(self.dataset.get_data(), self.data)

    def test_repeated_run(self):
        self.register_cleaners()
        first = self.pipeline.run()
        pd.testing.assert_frame_equal(self.pipeline.run(), first)

    def test_empty_pipeline(self):
        pd.testing.assert_frame_equal(self.pipeline.run(), self.data)
        self.assertEqual(self.pipeline.generate_report()["rows_removed"], 0)

    def test_invalid_dataset(self):
        with self.assertRaises(TypeError):
            CleaningPipeline(self.data)

    def test_invalid_cleaner(self):
        with self.assertRaises(TypeError):
            self.pipeline.add_cleaner("invalid")

    def test_report_before_run(self):
        with self.assertRaises(RuntimeError):
            self.pipeline.generate_report()

    def test_report_encapsulation(self):
        self.pipeline.run()
        report = self.pipeline.generate_report()
        report["before"]["rows"] = 999
        self.assertEqual(self.pipeline.generate_report()["before"]["rows"], 4)

    def test_report_invalidation(self):
        self.pipeline.run()
        self.pipeline.add_cleaner(DuplicateCleaner())
        with self.assertRaises(RuntimeError):
            self.pipeline.generate_report()

    def test_invalid_cleaner_return(self):
        self.pipeline.add_cleaner(InvalidCleaner())
        with self.assertRaises(TypeError):
            self.pipeline.run()
        with self.assertRaises(RuntimeError):
            self.pipeline.generate_report()

    def test_failed_cleaning(self):
        self.pipeline.add_cleaner(TextCleaner(["Unknown"]))
        with self.assertRaises(KeyError):
            self.pipeline.run()
        with self.assertRaises(RuntimeError):
            self.pipeline.generate_report()

if __name__ == "__main__":
    unittest.main()