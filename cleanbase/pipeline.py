"""pipeline.py - run several cleaners one after another."""

import pandas as pd

from .base import BaseCleaner


class CleaningPipeline:
    """Holds a list of cleaners and applies them in order (composition).

    Example:
        pipeline = CleaningPipeline()
        pipeline.add_cleaner(TextCleaner(["name"], case="title"))
        cleaned = pipeline.run(df)
    """

    def __init__(self, cleaners=None):
        """Start empty, or with a list of cleaners."""
        self.__cleaners = []
        for cleaner in cleaners or []:
            self.add_cleaner(cleaner)

    def add_cleaner(self, cleaner: BaseCleaner):
        """Add a cleaner to the end. Returns self so calls can be chained."""
        if not isinstance(cleaner, BaseCleaner):
            raise TypeError("cleaner must inherit from BaseCleaner")
        self.__cleaners.append(cleaner)
        return self

    def run(self, data: pd.DataFrame) -> pd.DataFrame:
        """Return a cleaned copy of data. The original is not changed."""
        if not isinstance(data, pd.DataFrame):
            raise TypeError("data must be a pandas DataFrame")
        result = data.copy()
        for cleaner in self.__cleaners:
            result = cleaner.clean(result)  # polymorphism
        return result

    def __len__(self) -> int:
        """Number of cleaners in the pipeline."""
        return len(self.__cleaners)

    def __repr__(self) -> str:
        names = ", ".join(type(c).__name__ for c in self.__cleaners)
        return f"CleaningPipeline([{names}])"
