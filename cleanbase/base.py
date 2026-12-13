"""base.py - the shared rule (contract) for every cleaner in CleanBase."""

from abc import ABC, abstractmethod

import pandas as pd


class BaseCleaner(ABC):
    """Abstract parent class for cleaning operations.

    You cannot create a BaseCleaner directly. Every cleaner class
    (MissingValueCleaner, DuplicateCleaner, TextCleaner) must inherit
    from it and write its own clean() method.
    """

    @staticmethod
    def _validate_dataframe(data: pd.DataFrame) -> None:
        """Raise TypeError if data is not a DataFrame."""
        if not isinstance(data, pd.DataFrame):
            raise TypeError("data must be a pandas DataFrame")

    @abstractmethod
    def clean(self, data: pd.DataFrame) -> pd.DataFrame:
        """Return a cleaned copy of the given DataFrame.

        Do not change the original data. Work on data.copy() instead.
        """
        pass
