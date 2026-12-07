# CleanBase

A Python library for data cleaning and preprocessing.

## About CleanBase

CleanBase is a Python library designed to simplify
data cleaning and preprocessing using object-oriented
programming.

It provides reusable classes for loading and inspecting
datasets, handling missing values, detecting and removing
duplicate records, and standardizing text data.

It also provides a cleaning pipeline that combines
multiple cleaning operations into a single workflow.

## Features

- Dataset loading and inspection
- Missing value handling
- Duplicate detection and removal
- Text standardization
- Automated cleaning pipeline and reporting

## Library Classes

| Class | Description |
|---|---|
| BaseCleaner | Defines the shared cleaning interface. |
| Dataset | Loads, stores, and inspects datasets. |
| DuplicateCleaner | Detects and removes duplicate records. |
| MissingValueCleaner | Handles missing values. |
| TextCleaner | Standardizes text data. |
| CleaningPipeline | Executes multiple cleaning operations. |

## Object-Oriented Programming Principles

CleanBase applies the following OOP principles:

- Encapsulation: Internal attributes are managed
  through methods and properties.
- Abstraction: BaseCleaner defines a shared interface.
- Inheritance: Cleaning classes inherit from BaseCleaner.
- Polymorphism: Different cleaning classes implement
  their own clean() method.

## Running Unit Tests

Run all available tests:

```bash
python -m unittest discover -s tests -v
```

## Contributors

Developed by CleanBased.

- Aranjuez - DuplicateCleaner
- Balistoy - BaseCleaner and Dataset
- Mier - MissingValueCleaner
- Pugoy - TextCleaner
- Quipanes - CleaningPipeline

## License

- MIT License
