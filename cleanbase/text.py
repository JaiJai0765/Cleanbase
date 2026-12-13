
"""text.py - text cleaning operations."""

import pandas as pd
from .base import BaseCleaner


class TextCleaner(BaseCleaner):
    """Cleans and standardizes text columns."""

    def __init__(self, columns: list[str] , case: str="lower"):
        """Configure nonempty text columns and the desired case."""
        if not isinstance(columns, list):
            raise TypeError("columns must be a list")

        if not all(isinstance(col, str) for col in columns):
            raise TypeError("Column names must be strings")

        if not columns:
            raise ValueError("Columns cannot be an empty list.")
        
        if not isinstance(case, str):
            raise TypeError("Case must be a string.")

        if case not in ["lower", "upper", "title"]:
            raise ValueError("Case must be 'lower', 'upper', or 'title'.")

        self._columns = columns.copy()
        self._case = case

    @property
    def columns(self) -> list[str]:
        """Return a copy of the selected columns."""
        return self._columns.copy()

    @property
    def case(self) -> str:
        """Return the desired case."""
        return self._case

    def _validate_columns(self, data: pd.DataFrame) -> None:
        """Check whether all selected columns exist."""

        for column in self._columns:
            if column not in data.columns:
                raise KeyError(
                    f"Column '{column}' does not exist in the DataFrame."
                )

    def strip_spaces(self, data: pd.DataFrame) -> pd.DataFrame:
        """Strip surrounding whitespace from strings in selected columns."""

        self._validate_dataframe(data)
        self._validate_columns(data)

        result = data.copy()

        for column in self._columns:
            result[column] = result[column].map(
                lambda value: value.strip()
                if isinstance(value, str) else value
            )

        return result

    def standardize_case(self, data: pd.DataFrame) -> pd.DataFrame:
        """Convert strings to the desired case, preserving nonstrings."""

        self._validate_dataframe(data)
        self._validate_columns(data)

        result = data.copy()

        for column in self._columns:
            result[column] = result[column].map(
                lambda value: getattr(value, self._case)()
                if isinstance(value, str) else value
            )

        return result

    def clean(self, data: pd.DataFrame) -> pd.DataFrame:
        """Strip spaces and standardize text case."""
        result = self.strip_spaces(data)
        result = self.standardize_case(result)

        return result
