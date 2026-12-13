"""Demonstrate the main functionalities of CleanBase."""

from pathlib import Path
from pprint import pprint

import pandas as pd

from cleanbase.dataset import Dataset
from cleanbase.missing import MissingValueCleaner
from cleanbase.duplicates import DuplicateCleaner
from cleanbase.text import TextCleaner
from cleanbase.pipeline import CleaningPipeline

def display_summary(data: pd.DataFrame) -> None:
    """Display the basic data quality information."""
    print("Total rows:", len(data))
    print("Total columns:", len(data.columns))
    print("Missing values:", data.isna().sum().sum())
    print("Duplicate rows:", data.duplicated().sum())

def main() -> None:
    """Demonstrate the complete data cleaning workflow."""

    print("=" * 60)
    print("CLEANBASE: DATA CLEANING LIBRARY")
    print("=" * 60)

    filename = input("Enter CSV filename or path: ").strip()

    if not filename:
        print("Error: Please enter a CSV filename.")
        return
    
    csv_path = Path(filename)
    
    if not csv_path.is_file():
        csv_path = Path(__file__).resolve().parent / "data" / filename
    
    if not csv_path.is_file():
        print("Error: CSV file not found.")
        return

    try:
        dataset = Dataset.load_csv(str(csv_path))
    except (OSError, ValueError) as error:
        print("Error loading CSV:", error)
        return
    original_data = dataset.get_data()

    print("\n1. ORIGINAL DATASET")
    print("-" * 60)

    print(original_data.head())

    print("\nDataset inspection:")
    pprint(dataset.inspect())

    print("\nOriginal data summary:")
    display_summary(original_data)

    text_columns = original_data.select_dtypes(
        include=["object", "string"]
    ).columns.tolist()

    duplicate_cleaner = DuplicateCleaner()
    
    missing_cleaner = MissingValueCleaner(
        strategy="drop"
    )

    pipeline = CleaningPipeline(dataset)

    if text_columns:
        text_cleaner = TextCleaner(
            columns=text_columns,
            case="lower"
        )

        pipeline.add_cleaner(text_cleaner)

    pipeline.add_cleaner(missing_cleaner)
    pipeline.add_cleaner(duplicate_cleaner)

    print("\n2. DETECTED DATA QUALITY ISSUES")
    print("-" * 60)

    print("Missing values per column:")
    print(missing_cleaner.count_missing(original_data))

    print("\nDuplicate records:")
    print(duplicate_cleaner.count_duplicates(original_data))

    print("\nText columns:")
    print(text_columns)

    print("\n3. EXECUTING CLEANING PIPELINE")
    print("-" * 60)

    cleaned_data = pipeline.run()

    print("\n4. CLEANED DATASET")
    print("-" * 60)

    print(cleaned_data.head())

    display_summary(cleaned_data)

    print("\n5. CLEANING REPORT")
    print("-" * 60)

    pprint(pipeline.generate_report())

    print("\n6. BEFORE AND AFTER COMPARISON")
    print("-" * 60)

    comparison = pd.DataFrame({
        "Before": [
            len(original_data),
            original_data.isna().sum().sum(),
            original_data.duplicated().sum()
        ],
        "After": [
            len(cleaned_data),
            cleaned_data.isna().sum().sum(),
            cleaned_data.duplicated().sum()
        ]
    }, index=[
        "Total rows",
        "Missing values",
        "Duplicate rows"
    ])

    print(comparison)

    print("\n7. ORIGINAL DATASET PRESERVATION")
    print("-" * 60)
    print("Original dataset unchanged:",
        dataset.get_data().equals(original_data))
    
    print("\nCleaning process completed.")
    
if __name__ == "__main__":
    main()