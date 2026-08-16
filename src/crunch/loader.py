"""loader.py
This is a file to hold the logic for loading a file.
"""

from pathlib import Path

from pandas import DataFrame, read_csv

from .exceptions import UnsupportedFileTypeError


def load_data(filepath) -> DataFrame:
    path = Path(filepath)

    if not path.exists:
        raise FileNotFoundError(f"File not found: {filepath}")
        return None

    if path.suffix != ".csv":
        raise UnsupportedFileTypeError(f"Unsupported File Type: {path.suffix}")
        return None

    return read_csv(path)
