"""missing.py - provides functionality for detecting and handling missing values."""

import pandas as pd

from .base import BaseCleaner


class MissingValueCleaner(BaseCleaner):
    """Identify and handle missing values in a DataFrame."""

    def __init__(self, strategy: str, fill_value: object = None):
        """Initialize the MissingValueCleaner object."""
        if not isinstance(strategy, str):
            raise TypeError("Strategy must be a string.")

        if strategy not in ("fill", "drop", "mean", "median", "mode"):
            raise ValueError("Strategy must be 'fill', 'drop', 'mean', 'median', or 'mode'.")

        if strategy == "fill":
            if not pd.api.types.is_scalar(fill_value) or pd.isna(fill_value):
                raise TypeError("Fill value must be a scalar for the fill strategy.")

        self._strategy = strategy
        self._fill_value = fill_value

    @property
    def strategy(self) -> str:
        """Return the selected cleaning strategy."""
        return self._strategy

    @property
    def fill_value(self) -> object:
        """Return the configured replacement value"""
        return self._fill_value

    def count_missing(self, data: pd.DataFrame) -> pd.Series:
        """Count missing values in each column of a DataFrame."""

        self._validate_dataframe(data)

        return data.isna().sum()

    def fill_missing(self, data: pd.DataFrame) -> pd.DataFrame:
        """Replace missing values with the configured fill value."""

        self._validate_dataframe(data)

        if not pd.api.types.is_scalar(self._fill_value) or pd.isna(self._fill_value):
            raise ValueError("A valid fill value must be provided for the fill strategy.")

        return data.fillna(value=self._fill_value).copy()

    def remove_missing(self, data: pd.DataFrame) -> pd.DataFrame:
        """Remove rows containing one or more missing values."""

        self._validate_dataframe(data)

        return data.dropna(axis=0, how="any").copy()

    def _fill_with_mean(self, data: pd.DataFrame) -> pd.DataFrame:
        """Replace missing numerical values with their column mean."""
        self._validate_dataframe(data)

        cleaned = data.copy()

        for column in cleaned.select_dtypes(include="number").columns:
            if cleaned[column].isna().all():
                continue

        mean_value = cleaned[column].mean()

        if pd.notna(mean_value):
            cleaned[column] = cleaned[column].fillna(mean_value)

        return cleaned

    def _fill_with_median(self, data: pd.DataFrame) -> pd.DataFrame:
        """Replace missing numerical values with their column median."""
        self._validate_dataframe(data)

        cleaned = data.copy()

        for column in cleaned.select_dtypes(include="number").columns:
            if cleaned[column].isna().all():
                continue

            median_value = cleaned[column].median()

            if pd.notna(median_value):
                cleaned[column] = cleaned[column].fillna(median_value)

        return cleaned   

    def _fill_with_mode(self, data: pd.DataFrame) -> pd.DataFrame:
        """Replace missing values with the most frequent column value."""
        self._validate_dataframe(data)

        cleaned = data.copy()

        for column in cleaned.columns:
            modes = cleaned[column].mode()

            if not modes.empty:
                cleaned[column] = cleaned[column].fillna(modes.iloc[0])

        return cleaned      

    def clean(self, data: pd.DataFrame) -> pd.DataFrame:
        """Execute the configured missing value cleaning strategy."""
        if self._strategy == "fill":
            return self.fill_missing(data)

        elif self._strategy == "drop":
            return self.remove_missing(data)

        elif self._strategy == "mean":
            return self._fill_with_mean(data)

        elif self._strategy == "median":
            return self._fill_with_median(data)

        elif self._strategy == "mode":
            return self._fill_with_mode(data)

        raise ValueError("Unsupported cleaning strategy.")
