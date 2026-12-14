# CleanBase

A Python library for data cleaning and preprocessing.

## About CleanBase

CleanBase is a Python library designed to simplify data cleaning
and preprocessing using object-oriented programming.

It provides reusable classes for loading and inspecting datasets,
handling missing values, detecting and removing duplicate records,
and standardizing text data.

It also provides a cleaning pipeline that combines multiple cleaning
operations into a single workflow.

The library is intended for students, beginner programmers, data
analysts, and individuals who work with structured datasets.
It helps reduce repetitive data cleaning tasks and prepares datasets
for further analysis.

## Features

- **Dataset Loading and Inspection** - Loads CSV files and provides
  information about the dataset, including its dimensions, missing
  values, duplicate records, and column data types.

- **Missing Value Handling** - Detects and handles missing values
  using fill, drop, mean, median, and mode strategies.

- **Duplicate Detection and Removal** - Counts and removes duplicate
  records based on all columns or selected columns.

- **Text Standardization** - Removes leading and trailing spaces
  and converts text to lowercase, uppercase, or title case.

- **Automated Cleaning Pipeline and Reporting** - Combines multiple
  cleaning operations into a single workflow and generates a
  before-and-after cleaning report.

## Requirements

- Python 3.10 or later
- pandas

## Installation

CleanBase is distributed on PyPI under the name `cleanbaseically` due to PyPI's project naming restrictions. However, the library retains its original Python import name, `cleanbase`.

Install the package using:

```bash
pip install cleanbaseically
```

Import the library using:

```python
from cleanbase import Dataset, CleaningPipeline
```

### Install from PyPI

```bash
pip install cleanbaseically
```

The required pandas dependency will be installed automatically.

Verify the installation:

```bash
python -m pip show cleanbaseically
```

### Install from Source

Clone the [GitHub repository](https://github.com/JaiJai0765/Cleanbase) or download it as a ZIP file. Open the project folder in your terminal and run:

```bash
python -m pip install .
```

For development purposes, install CleanBase in editable mode:

```bash
python -m pip install -e .
```

## Building the Package

CleanBase uses setuptools for package configuration and building.

The setup.py file defines the package metadata and dependencies,
while pyproject.toml specifies the build system.

Install the required packaging tools:

```bash
python -m pip install --upgrade setuptools wheel build twine
```

Build the package:

```bash
python -m build
```

The build process generates two distribution files inside the
dist/ directory:

- cleanbaseically-0.1.0.tar.gz
- cleanbaseically-0.1.0-py3-none-any.whl

Validate the generated distribution files:

```bash
python -m twine check --strict dist/*
```

These distribution files can be used for publication on TestPyPI and PyPI.

## Quick Start

```python
import pandas as pd
from cleanbase import Dataset

data = pd.DataFrame({
    "Name": ["Ana", "Ben", "Maria"],
    "Age": [20, None, 24]
})

dataset = Dataset(data)
print(dataset.inspect())
```

The inspect() method provides information about the dataset,
including its dimensions, missing values, duplicate records,
and column data types.

To load an existing CSV file:

```python
dataset = Dataset.load_csv("your_dataset.csv")
print(dataset.inspect())
```

## Library Classes

| Class | Description |
|---|---|
| BaseCleaner | Defines the shared cleaning interface and DataFrame validation. |
| Dataset | Loads, stores, and inspects datasets while protecting the original data. |
| MissingValueCleaner | Detects and handles missing values using configurable strategies. |
| DuplicateCleaner | Detects and removes duplicate records. |
| TextCleaner | Removes unnecessary whitespace and standardizes text case. |
| CleaningPipeline | Executes registered cleaning operations and generates a report. |

## Object-Oriented Programming Principles

CleanBase applies the following OOP principles:

- **Encapsulation** - Internal attributes are managed through
  methods and properties. The original dataset is protected
  from unintended modifications.

- **Abstraction** - BaseCleaner defines a shared cleaning
  interface that all cleaning classes must follow.

- **Inheritance** - MissingValueCleaner, DuplicateCleaner,
  and TextCleaner inherit from BaseCleaner.

- **Polymorphism** - Different cleaning classes implement
  their own clean() method, allowing the pipeline to execute
  different cleaning operations through a shared interface.

- **Composition** - CleaningPipeline combines a Dataset
  object and multiple cleaner objects into a single workflow.

## Running the Demonstration

Run the demonstration script from the project root:

```bash
python demo.py
```

When prompted, enter:

```text
sampledata_dirty_cafe_sales.csv
```

Users may also provide a different CSV filename or file path.

The demonstration script and sample dataset are available
in the GitHub repository. Download or clone the repository
to run the complete demonstration.

## Project Structure

```text
CleanBase/
├── cleanbase/
│   ├── __init__.py
│   ├── base.py
│   ├── dataset.py
│   ├── missing.py
│   ├── duplicates.py
│   ├── text.py
│   └── pipeline.py
├── tests/
│   ├── test_foundation.py
│   ├── test_missing.py
│   ├── test_duplicates.py
│   ├── test_text.py
│   └── test_pipeline.py
├── data/
│   └── sampledata_dirty_cafe_sales.csv
├── demo.py
├── setup.py
├── pyproject.toml
├── requirements.txt
├── LICENSE
├── .gitignore
└── README.md
```

## Running Unit Tests

CleanBase uses Python's built-in unittest framework to verify
the functionality of its classes and cleaning operations.

Run all available tests:

```bash
python -m unittest discover -s tests -v
```

Run a specific test file:

```bash
python -m unittest discover -s tests -p "test_duplicates.py" -v
```

The tests cover cleaning operations, input validation,
original data preservation, and pipeline integration.

## Testing and Verification

CleanBase v0.1.0 was published to [TestPyPI](https://test.pypi.org/project/cleanbase/0.1.0/) for pre-release verification. The package was installed in a separate virtual environment, and all six class imports, dependency checks, the cleaning pipeline, and supported cleaning strategies were verified. The project passed 57 unit tests, and the installed package successfully processed three CSV datasets, including cafe sales and retail store sales data.

## Limitations

- CleanBase is designed for structured data using pandas DataFrames.
- Placeholder strings such as `UNKNOWN` and `ERROR` are not automatically recognized as missing values.
- Statistical replacement requires valid values from which to calculate the replacement statistic.
- Removing rows containing missing values may result in significant data loss.
- Cleaning results depend on the selected columns, strategies, and order of operations.
- Text standardization may be inappropriate for case-sensitive identifiers.
- CleanBase does not automatically determine the most appropriate cleaning strategy for every dataset.

## Contributors

Developed by CleanBaseically.

| Member | Contribution |
|---|---|
| Aranjuez | DuplicateCleaner, demonstration script, and README documentation |
| Balistoy | BaseCleaner, Dataset, and package setup configuration |
| Mier | MissingValueCleaner, licensing, and coding standards |
| Pugoy | TextCleaner, docstrings, and usage examples |
| Quipanes | CleaningPipeline, package integration, and final testing |

## License

CleanBase is licensed under the MIT License.

See the [LICENSE](https://github.com/JaiJai0765/OOP-Final-Project/blob/main/LICENSE) file for more information.