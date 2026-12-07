
import pandas as pd

from .base import BaseCleaner


class MissingValueCleaner(BaseCleaner):
    """Identify and handle missing values in a DataFrame."""

    def __init__(self, strategy: str, fill_value: object = None):
        """Initialize the MissingValueCleaner object."""

        if not isinstance(strategy, str):
            raise TypeError("Strategy must be a string.")

        if strategy not in ("fill", "drop"):
            raise ValueError("Strategy must be 'fill' or 'drop'.")

        if strategy == "fill" and fill_value is None:
            raise ValueError(
                "A fill value must be provided for the fill strategy."
            )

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

        if not isinstance(data, pd.DataFrame):
            raise TypeError("Data must be a Pandas DataFrame.")

        return data.isna().sum()

    def fill_missing(self, data: pd.DataFrame) -> pd.DataFrame:
        """Replace missing values with the configured fill value.

        The original DataFrame remains unchanged.
        """

        if not isinstance(data, pd.DataFrame):
            raise TypeError("Data must be a Pandas DataFrame.")

        if self._fill_value is None:
            raise ValueError("A fill value must be provided.")

        return data.fillna(value=self._fill_value).copy()

    def remove_missing(self, data: pd.DataFrame) -> pd.DataFrame:
        """Remove rows containing one or more missing values.

        The original DataFrame remains unchanged.
        """

        if not isinstance(data, pd.DataFrame):
            raise TypeError("Data must be a Pandas DataFrame.")

        return data.dropna(axis=0, how="any").copy()

    def clean(self, data: pd.DataFrame) -> pd.DataFrame:
        """Execute the configured missing value cleaning strategy.

        Overrides the abstract clean method of BaseCleaner.
        """

        if self._strategy == "fill":
            return self.fill_missing(data)

        return self.remove_missing(data)
