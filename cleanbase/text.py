
"""text.py - text cleaning operations."""

import pandas as pd
from .base import BaseCleaner


class TextCleaner(BaseCleaner):
    """Cleans and standardizes text columns."""

    def __init__(self, columns, case="lower"):
        if not isinstance(columns, list):
            raise TypeError("columns must be a list")

        if not all(isinstance(col, str) for col in columns):
            raise TypeError("Column names must be strings")

        if case not in ["lower", "upper", "title"]:
            raise ValueError("Invalid case option")

        self._columns = columns.copy()
        self._case = case

    @property
    def columns(self):
        return self._columns.copy()

    @property
    def case(self):
        return self._case

    def strip_spaces(self, data):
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

    def standardize_case(self, data):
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

    def clean(self, data):
        result = self.strip_spaces(data)
        result = self.standardize_case(result)

        return result
