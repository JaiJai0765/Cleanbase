
"""Provides functionality for identifying and removing duplicate records."""

import pandas as pd
from .base import BaseCleaner

class DuplicateCleaner(BaseCleaner):
    """Identify and remove duplicate records from a DataFrame.

    Attributes:
        _subset (list[str] | None): Columns used to identify
            duplicate records. None means all columns are used."""

    def __init__(self, subset: list[str] | None = None):
        """Initialize the DuplicateCleaner object."""
        if subset is not None:
            if not isinstance(subset, list):
                raise TypeError("Subset must be a list or None.")

            if not all(isinstance(column, str) for column in subset):
                raise TypeError("Subset must contain only strings.")

            if not subset:
                raise ValueError("Subset cannot be an empty list.")

        self._subset = subset.copy() if subset is not None else None

    @property
    def subset(self) -> list[str] | None:
        """Return the columns used for duplicate comparison."""
        return self._subset.copy() if self._subset is not None else None

    def _validate_subset(self, data: pd.DataFrame) -> None:
        """Check whether the selected columns exist in the DataFrame."""

        if self._subset is not None:
            for column in self._subset:
                if column not in data.columns:
                    raise KeyError(
                        f"Column '{column}' does not exist in the DataFrame."
                    )

    def count_duplicates(self, data: pd.DataFrame) -> int:
        """Count duplicate records in the given DataFrame."""
        self._validate_dataframe(data)
        self._validate_subset(data)

        return int(
            data.duplicated(
                subset=self._subset,
                keep="first"
            ).sum()
        )

    def remove_duplicates(self, data: pd.DataFrame) -> pd.DataFrame:
        """Remove duplicate records from the given DataFrame."""
        self._validate_dataframe(data)
        self._validate_subset(data)

        return data.drop_duplicates(
            subset=self._subset,
            keep="first"
        ).copy()

    def clean(self, data: pd.DataFrame) -> pd.DataFrame:
        """Execute the duplicate cleaning operation."""
        return self.remove_duplicates(data)