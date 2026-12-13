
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
            raise ValueError("Invalid case option")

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

    def strip_spaces(self, data: pd.DataFrame) -> pd.DataFrame:
        """Strip surrounding whitespace from strings in selected columns."""
        if not isinstance(data, pd.DataFrame):
            raise TypeError("data must be a DataFrame")

        result = data.copy()

        for column in self._columns:
            if column not in result.columns:
                raise ValueError(f"Column '{column}' not found")

            result[column] = result[column].map(
                lambda value: value.strip()
                if isinstance(value, str) else value
            )

        return result

    def standardize_case(self, data: pd.DataFrame) -> pd.DataFrame:
        """Convert strings to the desired case, preserving nonstrings."""
        if not isinstance(data, pd.DataFrame):
            raise TypeError("data must be a DataFrame")

        result = data.copy()

        for column in self._columns:
            if column not in result.columns:
                raise ValueError(f"Column '{column}' not found")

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
