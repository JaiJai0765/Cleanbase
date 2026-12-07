"""dataset.py - the Dataset class stores, loads and inspects data."""

import pandas as pd


class Dataset:
    """Keeps a DataFrame safe and lets other code use it in a controlled way.

    The DataFrame is stored in a private attribute. Outside code can only
    get a copy of it, so the stored data cannot be changed by accident.

    Example:
        ds = Dataset.load_csv("students.csv")
        print(ds)             # Dataset(rows=100, columns=5)
        print(ds.inspect())   # summary dictionary
    """

    def __init__(self, data: pd.DataFrame):
        """Store a copy of the DataFrame in a private attribute.

        Args:
            data (pd.DataFrame): The data to store.

        Raises:
            TypeError: If data is not a Pandas DataFrame.
        """
        if not isinstance(data, pd.DataFrame):
            raise TypeError("data must be a pandas DataFrame")
        self.__data = data.copy()  # copy, so outside changes cannot affect us

    @staticmethod
    def load_csv(path: str) -> "Dataset":
        """Read a CSV file and return it as a Dataset.

        Args:
            path (str): Location of the CSV file.

        Returns:
            Dataset: A new Dataset holding the CSV data.

        Raises:
            FileNotFoundError: If the file does not exist.
            ValueError: If the file is empty (pandas raises EmptyDataError,
                which is a kind of ValueError).
        """
        data = pd.read_csv(path)
        return Dataset(data)

    def get_data(self) -> pd.DataFrame:
        """Return a copy of the DataFrame (the original stays safe).

        Returns:
            pd.DataFrame: A copy of the stored data.
        """
        return self.__data.copy()

    def inspect(self) -> dict:
        """Return a summary of the dataset as a dictionary.

        Returns:
            dict: A dictionary with these keys:
                rows            - number of rows
                columns         - number of columns
                missing_values  - missing count per column
                duplicate_rows  - number of repeated rows
                column_types    - data type of each column
        """
        return {
            "rows": len(self.__data),
            "columns": len(self.__data.columns),
            "missing_values": self.__data.isna().sum().to_dict(),
            "duplicate_rows": int(self.__data.duplicated().sum()),
            "column_types": self.__data.dtypes.astype(str).to_dict(),
        }

    def __repr__(self) -> str:
        """Text shown when you print the Dataset."""
        return (
            f"Dataset(rows={len(self.__data)}, "
            f"columns={len(self.__data.columns)})"
        )

    def __len__(self) -> int:
        """Number of rows, so len(dataset) works."""
        return len(self.__data)

    def __eq__(self, other) -> bool:
        """Two Datasets are equal if their DataFrames are the same."""
        if not isinstance(other, Dataset):
            return False
        return self.__data.equals(other.get_data())
