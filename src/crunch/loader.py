"""loader.py
This is a file to hold the logic for loading a file.
"""

from pandas import DataFrame, read_csv
from pathlib import Path
from .exceptions import UnsupportedFileTypeError

class FileTypeError(Exception):
    """To be raised when a file path doesnt match what is expected."""


def load_data(filepath) -> DataFrame:
    path = Path(filepath)

    if not path.exists:
        raise FileNotFoundError(f"File not found: {filepath}")
        return None

    if not path.suffix == ".csv":
        raise UnsupportedFileTypeError(f"Unsupported File Type: {path.suffix}")
        return None

    return read_csv(path)