"""Unit tests for MissingValueCleaner."""
import unittest
import pandas as pd
from cleanbase import BaseCleaner, MissingValueCleaner

class TestMissingValueCleaner(unittest.TestCase):
    def setUp(self):
        self.data = pd.DataFrame({"Value": [10., 10., 40., None]})

    def test_inheritance_and_properties(self):
        cleaner = MissingValueCleaner("fill", fill_value=0)
        self.assertIsInstance(cleaner, BaseCleaner)
        self.assertEqual(cleaner.strategy, "fill")
        self.assertEqual(cleaner.fill_value, 0)

    def test_count_missing(self):
        cleaner = MissingValueCleaner("drop")
        pd.testing.assert_series_equal(
            cleaner.count_missing(self.data), pd.Series({"Value": 1})
        )

    def test_fill_missing(self):
        cleaner = MissingValueCleaner("fill", fill_value=0)
        expected = pd.DataFrame({"Value": [10., 10., 40., 0.]})
        pd.testing.assert_frame_equal(cleaner.fill_missing(self.data), expected)
        pd.testing.assert_frame_equal(cleaner.clean(self.data), expected)

    def test_remove_missing(self):
        cleaner = MissingValueCleaner("drop")
        expected = self.data.iloc[:3].copy()
        pd.testing.assert_frame_equal(cleaner.remove_missing(self.data), expected)
        pd.testing.assert_frame_equal(cleaner.clean(self.data), expected)

    def test_mean(self):
        result = MissingValueCleaner("mean").clean(self.data)
        self.assertAlmostEqual(result.loc[3, "Value"], 20.)

    def test_median(self):
        result = MissingValueCleaner("median").clean(self.data)
        self.assertEqual(result.loc[3, "Value"], 10.)

    def test_mode(self):
        data = pd.DataFrame({"Name": ["Ana", "Ana", "Ben", None]})
        result = MissingValueCleaner("mode").clean(data)
        self.assertEqual(result.loc[3, "Name"], "Ana")

    def test_numeric_strategies_preserve_text(self):
        data = pd.DataFrame({"Name": ["Ana", None], "Value": [10., None]})
        for strategy in ("mean", "median"):
            with self.subTest(strategy=strategy):
                result = MissingValueCleaner(strategy).clean(data)
                self.assertTrue(pd.isna(result.loc[1, "Name"]))

    def test_all_missing_column(self):
        data = pd.DataFrame({"Value": [float("nan"), float("nan")]})
        for strategy in ("mean", "median", "mode"):
            with self.subTest(strategy=strategy):
                self.assertTrue(MissingValueCleaner(strategy).clean(data).isna().all().all())

    def test_original_data_unchanged(self):
        original = self.data.copy()
        for strategy in ("fill", "drop", "mean", "median", "mode"):
            with self.subTest(strategy=strategy):
                MissingValueCleaner(strategy, fill_value=0).clean(self.data)
                pd.testing.assert_frame_equal(self.data, original)

    def test_invalid_strategy_type(self):
        with self.assertRaises(TypeError):
            MissingValueCleaner(123)

    def test_invalid_strategy(self):
        with self.assertRaises(ValueError):
            MissingValueCleaner("unknown")

    def test_invalid_fill_value(self):
        # Matches the current missing.py constructor.
        for value in (None, [], float("nan")):
            with self.subTest(value=value):
                with self.assertRaises(TypeError):
                    MissingValueCleaner("fill", fill_value=value)

    def test_fill_method_without_value(self):
        with self.assertRaises(ValueError):
            MissingValueCleaner("drop").fill_missing(self.data)

    def test_invalid_dataframe(self):
        for strategy in ("fill", "drop", "mean", "median", "mode"):
            with self.subTest(strategy=strategy):
                with self.assertRaises(TypeError):
                    MissingValueCleaner(strategy, fill_value=0).clean([])

    def test_empty_dataframe(self):
        data = self.data.iloc[:0].copy()
        for strategy in ("fill", "drop", "mean", "median", "mode"):
            with self.subTest(strategy=strategy):
                pd.testing.assert_frame_equal(
                    MissingValueCleaner(strategy, fill_value=0).clean(data), data
                )

if __name__ == "__main__":
    unittest.main()