"""base.py - the shared rule (contract) for every cleaner in CleanBase."""

from abc import ABC, abstractmethod

import pandas as pd


class BaseCleaner(ABC):
    """Abstract parent class for cleaning operations.

    You cannot create a BaseCleaner directly. Every cleaner class
    (MissingValueCleaner, DuplicateCleaner, TextCleaner) must inherit
    from it and write its own clean() method.

    Every subclass also inherits _validate_dataframe(), so it can check
    its input without writing the same code again.
    """

    @abstractmethod
    def clean(self, data: pd.DataFrame) -> pd.DataFrame:
        """Return a cleaned copy of the given DataFrame.

        Do not change the original data. Work on data.copy() instead.

        Args:
            data (pd.DataFrame): DataFrame to clean.

        Returns:
            pd.DataFrame: A cleaned copy of the data.
        """
        pass

    @staticmethod
    def _validate_dataframe(data: pd.DataFrame) -> None:
        """Check that the input is a Pandas DataFrame.

        Subclasses can call it as self._validate_dataframe(data).

        Args:
            data (pd.DataFrame): The value to check.

        Raises:
            TypeError: If data is not a Pandas DataFrame.
        """
        if not isinstance(data, pd.DataFrame):
            raise TypeError("Data must be a Pandas DataFrame.")
