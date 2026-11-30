
"""Provides functionality for identifying and removing duplicate records."""

import pandas as pd
from .base import BaseCleaner


class DuplicateCleaner(BaseCleaner):
    """Identify and remove duplicate records from a DataFrame.

    Duplicate records can be identified using all columns or a
    specified subset of columns. The first occurrence of each
    duplicate record is retained.

    Attributes:
        _subset (list[str] | None): Columns used to identify
            duplicate records. None means all columns are used.
    """

    def __init__(self, subset: list[str] | None = None):
        """Initialize the DuplicateCleaner object.

        Args:
            subset (list[str] | None): Columns used for duplicate
                comparison. Defaults to None.

        Raises:
            TypeError: If subset is not a list of strings or None.
            ValueError: If subset is an empty list.
        """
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
        """Return the columns used for duplicate comparison.

        Returns:
            list[str] | None: A copy of the selected columns,
                or None if all columns are used.
        """
        return self._subset.copy() if self._subset is not None else None

    def count_duplicates(self, data: pd.DataFrame) -> int:
        """Count duplicate records in the given DataFrame.

        The first occurrence of each record is not counted
        as a duplicate.

        Args:
            data (pd.DataFrame): DataFrame to inspect.

        Returns:
            int: Number of duplicate records.

        Raises:
            TypeError: If data is not a Pandas DataFrame.
            KeyError: If a selected column does not exist.
        """
        if not isinstance(data, pd.DataFrame):
            raise TypeError("Data must be a Pandas DataFrame.")

        return int(
            data.duplicated(
                subset=self._subset,
                keep="first"
            ).sum()
        )

    def remove_duplicates(self, data: pd.DataFrame) -> pd.DataFrame:
        """Remove duplicate records from the given DataFrame.

        The first occurrence of each duplicate record is retained.
        The original DataFrame remains unchanged.

        Args:
            data (pd.DataFrame): DataFrame to clean.

        Returns:
            pd.DataFrame: A new DataFrame without duplicate records.

        Raises:
            TypeError: If data is not a Pandas DataFrame.
            KeyError: If a selected column does not exist.
        """
        if not isinstance(data, pd.DataFrame):
            raise TypeError("Data must be a Pandas DataFrame.")

        return data.drop_duplicates(
            subset=self._subset,
            keep="first"
        ).copy()

    def clean(self, data: pd.DataFrame) -> pd.DataFrame:
        """Execute the duplicate cleaning operation.

        Overrides the abstract clean method of BaseCleaner.

        Args:
            data (pd.DataFrame): DataFrame to clean.

        Returns:
            pd.DataFrame: A cleaned copy without duplicate records.

        Raises:
            TypeError: If data is not a Pandas DataFrame.
            KeyError: If a selected column does not exist.
        """
        return self.remove_duplicates(data)