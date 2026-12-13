"""pipeline.py - run several cleaners one after another."""

import pandas as pd
from copy import deepcopy
from .base import BaseCleaner
from .dataset import Dataset


class CleaningPipeline:
    """Execute cleaning operations and generate a cleaningreport."""

    def __init__(self, dataset:Dataset):
        """Initialize the cleaning pipeline with a dataset."""
        if not isinstance(dataset, Dataset):
            raise TypeError("dataset must be an instance of Dataset")
        self._dataset = dataset
        self._cleaners: list[BaseCleaner] = []
        self._report: dict | None = None

    def add_cleaner(self, cleaner: BaseCleaner) -> None:
        """Register a cleaner to be applied in the pipeline."""
        if not isinstance(cleaner, BaseCleaner):
            raise TypeError("cleaner must inherit from BaseCleaner")
        self._cleaners.append(cleaner)
        self._report = None

    def run(self) -> pd.DataFrame:
        """Return a cleaned copy of data. The original is not changed."""
        self._report = None
        data = self._dataset.get_data()
        before = self._summarize(data)

        for cleaner in self._cleaners:
            data = cleaner.clean(data)
            if not isinstance(data, pd.DataFrame):
                raise TypeError("clean() must return a DataFrame")

        after = self._summarize(data)

        self._report = {
            "before": before,
            "after": after,
            "rows_removed": before["rows"] - after["rows"]
        }

        return data

    @staticmethod
    def _summarize(data: pd.DataFrame) -> dict:
        """Count rows, columns, missing cells and exact duplicate rows."""
        return {
            "rows": len(data),
            "columns": len(data.columns),
            "missing_values": int(data.isna().sum().sum()),
            "duplicate_rows": int(data.duplicated().sum())
        }

    def generate_report(self) -> dict:
        """Return the cleaning report."""
        if self._report is None:
            raise RuntimeError("No report available. Run the pipeline first.")
        return deepcopy(self._report)
