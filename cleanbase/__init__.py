"""CleanBase: A Python library for data cleaning and preprocessing."""

from .base import BaseCleaner
from .dataset import Dataset
#from .missing import MissingValueCleaner
from .duplicates import DuplicateCleaner
#from .text import TextCleaner
#from .pipeline import CleaningPipeline

__version__ = "0.1.0"

__all__ = [
    "BaseCleaner",
    "Dataset",
    #"MissingValueCleaner",
    "DuplicateCleaner",
    #"TextCleaner",
    #"CleaningPipeline"
]